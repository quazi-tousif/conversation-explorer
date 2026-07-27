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

    