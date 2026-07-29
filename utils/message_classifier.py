from models.message_category import MessageCategory


class MessageClassifier:

    REACTION_PREFIXES = (
        "Reacted ",
        "Removed a reaction",
    )

    CALL_PREFIXES = (
        "Started a call",
        "Missed a call",
        "Ended the call",
        "Voice call",
        "Video call",
    )

    SYSTEM_PREFIXES = (
        "You changed",
        "Changed the group",
        "Named the group",
        "Created the group",
        "Added ",
        "Left the chat",
        "Removed ",
    )

    def classify(self, message):

        if message.sender == "Meta AI":
            return MessageCategory.AI

        if message.share is not None:
            return MessageCategory.SHARE

        if message.media:
            return MessageCategory.MEDIA

        text = message.text or ""

        for prefix in self.REACTION_PREFIXES:
            if text.startswith(prefix):
                return MessageCategory.REACTION

        for prefix in self.CALL_PREFIXES:
            if text.startswith(prefix):
                return MessageCategory.CALL

        for prefix in self.SYSTEM_PREFIXES:
            if text.startswith(prefix):
                return MessageCategory.SYSTEM

        if text:
            return MessageCategory.HUMAN

        return MessageCategory.UNKNOWN