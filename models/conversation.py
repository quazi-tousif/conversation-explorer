from dataclasses import dataclass, field

from models.message import Message


@dataclass
class Conversation:
    title: str
    participants: list[str]

    thread_path: str = ""
    is_still_participant: bool = True
    magic_words: list[str] = field(default_factory=list)

    messages: list[Message] = field(default_factory=list)

    def add_message(self, message: Message):
        self.messages.append(message)