from enum import Enum


class MessageCategory(Enum):

    HUMAN = "Human"

    SYSTEM = "System"

    REACTION = "Reaction"

    CALL = "Call"

    AI = "AI"

    MEDIA = "Media"

    SHARE = "Share"

    UNKNOWN = "Unknown"
    