from models.export import InstagramExport
from models.message import Message
from models.search_query import SearchQuery


class SearchEngine:

    def search(
        self,
        instagram: InstagramExport,
        query: SearchQuery
    ) -> list[Message]:

        results = []

        for conversation in instagram.conversations:

            for message in conversation.messages:

                if not self.matches(
                    conversation,
                    message,
                    query
                ):
                    continue

                results.append(message)

        return results

    def matches(
        self,
        conversation,
        message: Message,
        query: SearchQuery
    ) -> bool:

        # Keyword
        if query.keyword:

            if message.text is None:
                return False

            if query.keyword.lower() not in message.text.lower():
                return False

        # Sender
        if query.sender:

            if message.sender != query.sender:
                return False

        # Message Type
        if query.message_type:

            if message.message_type != query.message_type:
                return False

        # Platform
        if query.platform:

            if message.share is None:
                return False

            if message.share.platform.lower() != query.platform.lower():
                return False

        # Start Date
        if query.start_date:

            if message.timestamp < query.start_date:
                return False

        # End Date
        if query.end_date:

            if message.timestamp > query.end_date:
                return False


        # Conversation Title
        if query.conversation_title:

            if (
                query.conversation_title.lower()
                not in conversation.title.lower()
            ):
                return False

        # Participant
        if query.participant:

            found = False

            for participant in conversation.participants:

                if (
                    query.participant.lower()
                    in participant.lower()
                ):
                    found = True
                    break

            if not found:
                return False

        # Has Media
        if query.has_media is not None:

            if bool(message.media) != query.has_media:
                return False

        # Has Reactions
        if query.has_reactions is not None:

            if bool(message.reactions) != query.has_reactions:
                return False

        return True