from datetime import datetime

from models.conversation import Conversation
from models.message import Message

conversation = Conversation(
    participants=["Alice", "You"]
)

conversation.add_message(
    Message(
        sender="Alice",
        timestamp=datetime.now(),
        text="Listen to this!",
        links=["https://spotify.com/..."],
        attachments=[]
    )
)

conversation.add_message(
    Message(
        sender="You",
        timestamp=datetime.now(),
        text="I'll check it out.",
        links=[],
        attachments=[]
    )
)

print(conversation)