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

    def session_count(
        self,
        conversation,
        gap=timedelta(minutes=30)
    ):

        return len(
            self.detect_sessions(
                conversation,
                gap
            )
        )

    def average_session_duration(
        self,
        conversation,
        gap=timedelta(minutes=30)
    ):

        sessions = self.detect_sessions(
            conversation,
            gap
        )

        if not sessions:
            return timedelta()

        total_duration = sum(
            (
                session.duration
                for session in sessions
            ),
            timedelta()
        )

        return (
            total_duration
            / len(sessions)
        )

    def sessions_per_participant(
        self,
        conversation,
        gap=timedelta(minutes=30)
    ):

        sessions = self.detect_sessions(
            conversation,
            gap
        )

        counts = {}

        for session in sessions:

            for participant in session.participants:

                counts[participant] = (
                    counts.get(participant, 0) + 1
                )

        return counts

    def session_starts_per_participant(
        self,
        conversation,
        gap=timedelta(minutes=30)
    ):

        sessions = self.detect_sessions(
            conversation,
            gap
        )

        counts = {}

        for session in sessions:

            if session.starter is None:
                continue

            counts[session.starter] = (
                counts.get(session.starter, 0) + 1
            )

        return counts

    def session_finishes_per_participant(
        self,
        conversation,
        gap=timedelta(minutes=30)
    ):

        sessions = self.detect_sessions(
            conversation,
            gap
        )

        counts = {}

        for session in sessions:

            if session.finisher is None:
                continue

            counts[session.finisher] = (
                counts.get(session.finisher, 0) + 1
            )

        return counts

    def average_messages_per_minute(
        self,
        conversation,
        gap=timedelta(minutes=30)
    ):

        sessions = self.detect_sessions(
            conversation,
            gap
        )

        if not sessions:
            return 0

        rates = [
            session.messages_per_minute
            for session in sessions
            if session.message_count > 1
        ]

        if not rates:
            return 0

        return round(
            sum(rates) / len(rates),
            2
        )

    def average_messages_per_hour(
        self,
        conversation,
        gap=timedelta(minutes=30)
    ):

        return round(
            self.average_messages_per_minute(
                conversation,
                gap
            ) * 60,
            2
        )

    def average_text_messages_per_minute(
        self,
        conversation,
        gap=timedelta(minutes=30)
    ):

        sessions = self.detect_sessions(
            conversation,
            gap
        )

        rates = []

        for session in sessions:

            minutes = (
                session.duration.total_seconds()
                / 60
            )

            if minutes <= 0:
                continue

            rates.append(
                session.text_message_count
                / minutes
            )

        if not rates:
            return 0

        return round(
            sum(rates) / len(rates),
            2
        )

    def session_message_balance(
        self,
        session
    ):

        counts = session.messages_per_sender

        if not counts:
            return {}

        total = sum(
            counts.values()
        )

        return {
            sender: round(
                (count / total) * 100,
                2
            )
            for sender, count in counts.items()
        }

    def average_session_message_balance(
        self,
        conversation,
        gap=timedelta(minutes=30)
    ):

        sessions = self.detect_sessions(
            conversation,
            gap
        )

        if not sessions:
            return {}

        participants = set()

        for session in sessions:
            participants.update(
                session.participants
            )

        balances = {
            participant: []
            for participant in participants
        }

        for session in sessions:

            balance = self.session_message_balance(
                session
            )

            for participant in participants:

                balances[participant].append(
                    balance.get(
                        participant,
                        0
                    )
                )

        return {
            sender: round(
                sum(values) / len(values),
                2
            )
            for sender, values in balances.items()
        }