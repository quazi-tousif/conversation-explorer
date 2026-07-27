from dataclasses import dataclass
from datetime import datetime

from models.message_type import MessageType


@dataclass
class SearchQuery:

    # Message filters
    keyword: str | None = None
    sender: str |None = None
    message_type: MessageType | None = None

    # Share filters
    platform: str | None = None

    # Date filters
    start_date: datetime | None = None
    end_date: datetime | None = None

    # Media filters
    has_media: bool | None = None

    # Reaction filters
    has_reactions: bool | None = None

    # Conversation filters
    conversation_title: str | None = None

    participant: str | None = None