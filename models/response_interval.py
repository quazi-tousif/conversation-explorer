from dataclasses import dataclass
from datetime import timedelta

from models.response_category import ResponseCategory
from models.message import Message


@dataclass
class ResponseInterval:

    responder: str

    previous_sender: str

    delay: timedelta

    category: ResponseCategory | None = None

    previous_message: Message | None = None

    response_message: Message | None = None

    