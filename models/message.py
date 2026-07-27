from dataclasses import dataclass
from datetime import datetime


@dataclass
class Message:
    sender: str
    timestamp: datetime
    text: str
    links: list[str]
    attachments: list[str]