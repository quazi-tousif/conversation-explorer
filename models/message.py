from dataclasses import dataclass, field
from datetime import datetime

from models.message_type import MessageType

from models.share import Share
from models.media import Media
from models.reaction import Reaction


@dataclass
class Message:
    sender: str
    timestamp: datetime
    text: str | None
    message_type: MessageType = MessageType.TEXT
    share: Share | None = None
    media: list[Media] = field(default_factory=list)
    reactions: list[Reaction] = field(default_factory=list)