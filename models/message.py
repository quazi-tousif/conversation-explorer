from dataclasses import dataclass, field
from datetime import datetime

from models.message_type import MessageType
from models.message_category import MessageCategory

from models.share import Share
from models.media import Media
from models.reaction import Reaction


@dataclass
class Message:

    sender: str

    timestamp: datetime

    text: str | None

    message_type: MessageType = MessageType.TEXT

    message_category: MessageCategory = (
        MessageCategory.UNKNOWN
    )

    share: Share | None = None

    media: list[Media] = field(
        default_factory=list
    )

    reactions: list[Reaction] = field(
        default_factory=list
    )

    @property
    def is_human(self):
        return (
            self.message_category
            == MessageCategory.HUMAN
        )

    @property
    def is_system(self):
        return (
            self.message_category
            == MessageCategory.SYSTEM
        )

    @property
    def is_reaction(self):
        return (
            self.message_category
            == MessageCategory.REACTION
        )

    @property
    def is_call(self):
        return (
            self.message_category
            == MessageCategory.CALL
        )

    @property
    def is_ai(self):
        return (
            self.message_category
            == MessageCategory.AI
        )

    @property
    def is_share(self):
        return (
            self.message_category
            == MessageCategory.SHARE
        )

    @property
    def is_media(self):
        return (
            self.message_category
            == MessageCategory.MEDIA
        )