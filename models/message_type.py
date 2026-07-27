from enum import Enum


class MessageType(Enum):
    TEXT = "Text"
    LINK = "Link"
    SPOTIFY = "Spotify"
    YOUTUBE = "YouTube"
    IMAGE = "Image"
    VIDEO = "Video"
    AUDIO = "Audio"
    FILE = "File"
    STICKER = "Sticker"
    REEL = "Instagram Reel"
    POST = "Instagram Post"
    UNKNOWN = "Unknown"