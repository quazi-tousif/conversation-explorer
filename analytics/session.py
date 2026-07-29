from datetime import timedelta

from models.session import Session


class SessionAnalyzer:

    def detect_sessions(
        self,
        conversation,
        gap=timedelta(minutes=30)
    ):

        sessions = []

        if not conversation.messages:
            return sessions

        current = Session(
            start=conversation.messages[0].timestamp,
            end=conversation.messages[0].timestamp
        )

        current.add_message(
            conversation.messages[0]
        )

        previous = conversation.messages[0]

        for message in conversation.messages[1:]:

            if (
                message.timestamp
                - previous.timestamp
            ) > gap:

                sessions.append(current)

                current = Session(
                    start=message.timestamp,
                    end=message.timestamp
                )

            current.add_message(message)

            previous = message

        sessions.append(current)

        return sessions

    def longest_session(
        self,
        conversation,
        gap=timedelta(minutes=30)
    ):

        sessions = self.detect_sessions(
            conversation,
            gap
        )

        return max(
            sessions,
            key=lambda session: session.duration
        )

    def largest_session(
        self,
        conversation,
        gap=timedelta(minutes=30)
    ):

        sessions = self.detect_sessions(
            conversation,
            gap
        )

        return max(
            sessions,
            key=lambda session: session.message_count
        )

    def average_session_length(
        self,
        conversation,
        gap=timedelta(minutes=30)
    ):

        sessions = self.detect_sessions(
            conversation,
            gap
        )

        return (
            sum(
                session.message_count
                for session in sessions
            )
            / len(sessions)
        )