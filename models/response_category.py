from enum import Enum


class ResponseCategory(Enum):

    INSTANT = "Instant"

    QUICK = "Quick"

    NORMAL = "Normal"

    DELAYED = "Delayed"

    LONG_BREAK = "Long Break"

    OFFLINE = "Offline"

    RESUMED = "Conversation Resumed"