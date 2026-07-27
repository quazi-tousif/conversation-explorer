from dataclasses import dataclass
from datetime import datetime

from models.message_type import MessageType


@dataclass
class Message:
    sender: str
    timestamp: datetime
    text: str | None
    links: list[str]
    attachments: list[str]
    message_type: MessageType = MessageType.TEXT