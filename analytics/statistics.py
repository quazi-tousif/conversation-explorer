from collections import Counter
from datetime import timedelta

from models.conversation import Conversation
from models.message import Message


class StatisticsEngine:

    def total_messages(
        self,
        conversation: Conversation
    ) -> int:

        return len(conversation.messages)

    def messages_per_sender(
        self,
        conversation: Conversation
    ) -> dict[str, int]:

        counts = Counter()

        for message in conversation.messages:
            counts[message.sender] += 1

        return dict(counts)

    def message_percentage_per_sender(
        self,
        conversation: Conversation
    ) -> dict[str, float]:

        total = self.total_messages(conversation)

        if total == 0:
            return {}

        counts = self.messages_per_sender(
            conversation
        )

        return {
            sender: round(
                (count / total) * 100,
                2
            )
            for sender, count in counts.items()
        }

    def text_messages_per_sender(
        self,
        conversation: Conversation
    ) -> dict[str, int]:

        counts = Counter()

        for message in conversation.messages:

            if message.text:
                counts[message.sender] += 1

        return dict(counts)

    def average_words_per_sender(
        self,
        conversation: Conversation
    ) -> dict[str, float]:

        word_counts = Counter()
        message_counts = Counter()

        for message in conversation.messages:

            if not message.text:
                continue

            word_counts[message.sender] += len(
                message.text.split()
            )

            message_counts[message.sender] += 1

        return {
            sender: round(
                word_counts[sender]
                / message_counts[sender],
                2
            )
            for sender in message_counts
        }

    def shares_per_sender(
        self,
        conversation: Conversation
    ) -> dict[str, int]:

        counts = Counter()

        for message in conversation.messages:

            if message.share is not None:
                counts[message.sender] += 1

        return dict(counts)

    def media_per_sender(
        self,
        conversation: Conversation
    ) -> dict[str, int]:

        counts = Counter()

        for message in conversation.messages:

            if message.media:
                counts[message.sender] += len(
                    message.media
                )

        return dict(counts)

    def reactions_received_per_sender(
        self,
        conversation: Conversation
    ) -> dict[str, int]:

        counts = Counter()

        for message in conversation.messages:

            for reaction in message.reactions:

                counts[message.sender] += 1

        return dict(counts)

    def first_message(
        self,
        conversation: Conversation
    ) -> Message | None:

        if not conversation.messages:
            return None

        return conversation.messages[0]

    def last_message(
        self,
        conversation: Conversation
    ) -> Message | None:

        if not conversation.messages:
            return None

        return conversation.messages[-1]

    def conversation_duration(
        self,
        conversation: Conversation
    ) -> timedelta:

        if len(conversation.messages) < 2:
            return timedelta()

        return (
            conversation.messages[-1].timestamp
            - conversation.messages[0].timestamp
        )
    
    from math import ceil
    def average_messages_per_day(self, conversation):
        
        duration = self.conversation_duration(conversation)

        days = max(duration.days + 1, 1)

        return round(
            len(conversation.messages) / days,
            2
        )

    def average_words_per_message(self, conversation):

        total_words = 0
        total_messages = 0

        for message in conversation.messages:

            if not message.text:
                continue

            total_messages += 1
            total_words += len(message.text.split())

        if total_messages == 0:
            return 0

        return round(
            total_words / total_messages,
            2
        )

    def messages_by_type(self, conversation):

        counts = {}

        for message in conversation.messages:

            message_type = message.message_type.value

            counts[message_type] = (
                counts.get(message_type, 0) + 1
            )

        return counts

    def shares_by_platform(self, conversation):

        counts = {}

        for message in conversation.messages:

            if message.share is None:
                continue

            platform = message.share.platform

            counts[platform] = (
                counts.get(platform, 0) + 1
            )

        return counts

    def reactions_by_emoji(self, conversation):

        counts = {}

        for message in conversation.messages:

            for reaction in message.reactions:

                emoji = reaction.emoji

                counts[emoji] = (
                    counts.get(emoji, 0) + 1
                )

        return counts

    def message_share_difference(
        self,
        conversation: Conversation
    ) -> dict[str, float]:

        percentages = (
            self.message_percentage_per_sender(
                conversation
            )
        )

        if not percentages:
            return {}

        highest = max(
            percentages.values()
        )

        return {
            sender: round(
                highest - percentage,
                2
            )
            for sender, percentage
            in percentages.items()
        }

    def message_count_difference(
        self,
        conversation: Conversation
    ) -> dict[str, float]:

        counts = self.messages_per_sender(
            conversation
        )

        if not counts:
            return {}

        highest = max(
            counts.values()
        )

        return {
            sender: round(
                (
                    (highest - count)
                    / count
                ) * 100,
                2
            )
            if count > 0 else 0
            for sender, count
            in counts.items()
        }

    def words_per_message_difference(
        self,
        conversation: Conversation
    ) -> dict[str, float]:

        averages = (
            self.average_words_per_sender(
                conversation
            )
        )

        if not averages:
            return {}

        highest = max(
            averages.values()
        )

        return {
            sender: round(
                (
                    (highest - average)
                    / average
                ) * 100,
                2
            )
            if average > 0 else 0
            for sender, average
            in averages.items()
        }

    def shares_difference_per_sender(
        self,
        conversation: Conversation
    ) -> dict[str, float]:

        shares = self.shares_per_sender(
            conversation
        )

        if not shares:
            return {}

        highest = max(
            shares.values()
        )

        return {
            sender: round(
                (
                    (highest - count)
                    / count
                ) * 100,
                2
            )
            if count > 0 else 0
            for sender, count
            in shares.items()
        }

    def media_difference_per_sender(
        self,
        conversation: Conversation
    ) -> dict[str, float]:

        media = self.media_per_sender(
            conversation
        )

        if not media:
            return {}

        highest = max(
            media.values()
        )

        return {
            sender: round(
                (
                    (highest - count)
                    / count
                ) * 100,
                2
            )
            if count > 0 else 0
            for sender, count
            in media.items()
        }

    