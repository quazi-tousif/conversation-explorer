from dataclasses import dataclass, field

from models.conversation import Conversation


@dataclass
class InstagramExport:
    conversations: list[Conversation] = field(default_factory=list)

    def add_conversation(self, conversation: Conversation):
        self.conversations.append(conversation)