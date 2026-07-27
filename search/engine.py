from models.conversation import Conversation
from models.message import Message


class SearchEngine:

    def search_by_keyword(
        self,
        conversation: Conversation,
        keyword: str
    ) -> list[Message]:

        keyword = keyword.lower()

        results = []

        for message in conversation.messages:

            if message.text is None:
                continue

            if keyword in message.text.lower():
                results.append(message)

        return results