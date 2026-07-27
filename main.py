from analytics.response import ResponseAnalyzer
from parsers.instagram import InstagramParser
from analytics.response_categories import (
    RESPONSE_CATEGORIES
)

parser = InstagramParser()

instagram = parser.load_export(
    "data/your_instagram_activity/messages/inbox"
)

conversation = max(
    instagram.conversations,
    key=lambda c: len(c.messages)
)

analyzer = ResponseAnalyzer()

print("=" * 60)

print("=" * 60)
print("Response Classification Rules")
print("=" * 60)

for rule in RESPONSE_CATEGORIES:

    print(
        f"{rule['category'].value:<22}"
        f"{rule['label']}"
    )

print()

print(conversation.title)

print("\nAverage Response Times\n")

for stat in analyzer.average_response_times(
    conversation
):

    print("=" * 50)
    print(stat.sender)

    print("Responses :", stat.total_responses)

    print("Average   :", stat.average)

    print("Q1        :", stat.q1)
    print("Median    :", stat.median)
    print("Q3        :", stat.q3)

    print("IQR       :", stat.iqr)
    print("Fence     :", stat.upper_fence)

    print("P90       :", stat.p90)
    print("P95       :", stat.p95)
    print("P99       :", stat.p99)

    print("Fastest   :", stat.fastest)
    print("Slowest   :", stat.slowest)

    print("Outliers  :", len(stat.outliers))

    if stat.outliers:

        print("\nLargest Outlier:")

        print(
            max(
                interval.delay
                for interval
                in stat.outliers
            )
        )

    print()

    print("\nResponse Categories")

    for (
        category,
        count
    ) in stat.category_counts.items():

        percent = stat.category_percentages[
            category
        ]

        print(
            f"{category.value:<22}"
            f"{count:>6}"
            f" ({percent:5.1f}%)"
        )