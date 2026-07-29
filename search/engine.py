from models.export import InstagramExport
from models.conversation import Conversation
from models.message import Message
from models.search_query import SearchQuery


class SearchEngine:

    def search(
        self,
        source,
        query: SearchQuery
    ) -> list[Message]:

        results = []

        if isinstance(source, Conversation):

            conversations = [source]

        elif isinstance(source, InstagramExport):

            conversations = source.conversations

        else:

            raise TypeError(
                "Search source must be a "
                "Conversation or InstagramExport."
            )

        for conversation in conversations:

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
        conversation: Conversation,
        message: Message,
        query: SearchQuery
    ) -> bool:

        # Keyword
        if query.keyword:

            keyword = query.keyword.lower()

            text_match = (
                message.text is not None
                and keyword in message.text.lower()
            )

            share_match = False

            if message.share:

                title = message.share.title or ""
                creator = message.share.creator or ""

                share_match = (
                    keyword in title.lower()
                    or keyword in creator.lower()
                )

            if not text_match and not share_match:
                return False


        # Sender
        if query.sender:

            if (
                query.sender.lower()
                not in message.sender.lower()
            ):
                return False


        # Message Type
        if query.message_type:

            if (
                message.message_type
                != query.message_type
            ):
                return False


        # Platform
        if query.platform:

            if message.share is None:
                return False

            if (
                message.share.platform.lower()
                != query.platform.lower()
            ):
                return False


        # Start Date
        if query.start_date:

            if (
                message.timestamp
                < query.start_date
            ):
                return False


        # End Date
        if query.end_date:

            if (
                message.timestamp
                > query.end_date
            ):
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

            if (
                bool(message.media)
                != query.has_media
            ):
                return False


        # Has Reactions
        if query.has_reactions is not None:

            if (
                bool(message.reactions)
                != query.has_reactions
            ):
                return False


        return True