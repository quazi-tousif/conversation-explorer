from enum import Enum


class MessageType(Enum):
    TEXT = "Text"
    SHARE = "Share"
    IMAGE = "Image"
    VIDEO = "Video"
    AUDIO = "Audio"
    FILE = "File"
    STICKER = "Sticker"
    UNKNOWN = "Unknown"