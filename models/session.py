from collections import Counter
from dataclasses import dataclass, field
from datetime import datetime, timedelta

from models.message import Message


@dataclass
class Session:

    start: datetime

    end: datetime

    messages: list[Message] = field(
        default_factory=list
    )

    @property
    def duration(self) -> timedelta:

        return self.end - self.start

    @property
    def message_count(self) -> int:

        return len(self.messages)

    @property
    def participants(self):

        return {

            message.sender
            for message in self.messages

        }

    @property
    def first_message(self):

        if not self.messages:
            return None

        return self.messages[0]

    @property
    def last_message(self):

        if not self.messages:
            return None

        return self.messages[-1]

    @property
    def starter(self):

        if not self.messages:
            return None

        return self.first_message.sender

    @property
    def finisher(self):

        if not self.messages:
            return None

        return self.last_message.sender

    @property
    def messages_per_sender(self):

        counts = Counter()

        for message in self.messages:
            counts[message.sender] += 1

        return dict(counts)

    @property
    def text_messages(self):

        return [

            message

            for message in self.messages

            if message.text

        ]

    @property
    def text_message_count(self):

        return len(
            self.text_messages
        )

    @property
    def media_message_count(self):

        return sum(

            len(message.media)

            for message in self.messages

        )

    @property
    def share_count(self):

        return sum(

            1

            for message in self.messages

            if message.share is not None

        )

    @property
    def reaction_count(self):

        return sum(

            len(message.reactions)

            for message in self.messages

        )

    @property
    def human_messages(self):

        return [

            message

            for message in self.messages

            if message.is_human

        ]

    @property
    def human_message_count(self):

        return len(
            self.human_messages
        )

    @property
    def first_human_message(self):

        if not self.human_messages:
            return None

        return self.human_messages[0]

    @property
    def last_human_message(self):

        if not self.human_messages:
            return None

        return self.human_messages[-1]

    @property
    def ai_message_count(self):

        return sum(

            1

            for message in self.messages

            if message.is_ai

        )

    @property
    def system_message_count(self):

        return sum(

            1

            for message in self.messages

            if message.is_system

        )

    @property
    def reaction_notification_count(self):

        return sum(

            1

            for message in self.messages

            if message.is_reaction

        )

    @property
    def call_event_count(self):

        return sum(

            1

            for message in self.messages

            if message.is_call

        )

    @property
    def messages_per_minute(self):

        minutes = self.duration.total_seconds() / 60

        if minutes == 0:
            return float(self.message_count)

        return (
            self.message_count
            / minutes
        )

    @property
    def average_seconds_per_message(self):

        if self.message_count <= 1:
            return 0

        return (
            self.duration.total_seconds()
            / (self.message_count - 1)
        )

    def add_message(
        self,
        message: Message
    ):

        self.messages.append(message)

        self.end = message.timestamp