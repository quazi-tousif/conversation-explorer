from dataclasses import dataclass, field

from models.message import Message


@dataclass
class Conversation:
    participants: list[str]
    messages: list[Message] = field(default_factory=list)

    def add_message(self, message: Message):
        self.messages.append(message)