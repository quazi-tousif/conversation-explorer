from collections import Counter, defaultdict
from statistics import mean

class FlowAnalyzer:

    def starter_counts(
        self,
        sessions
    ):

        counts = Counter()

        for session in sessions:

            counts[
                session.starter
            ] += 1

        return counts


    def finisher_counts(
        self,
        sessions
    ):

        counts = Counter()

        for session in sessions:

            counts[
                session.finisher
            ] += 1

        return counts

    def average_messages_by_starter(
        self,
        sessions
    ):

        grouped = defaultdict(list)

        for session in sessions:

            grouped[
                session.starter
            ].append(
                session.message_count
            )

        return {

            sender: mean(values)

            for sender, values
            in grouped.items()

        }

    def average_duration_by_starter(
        self,
        sessions
    ):

        grouped = defaultdict(list)

        for session in sessions:

            grouped[
                session.starter
            ].append(
                session.duration.total_seconds()
            )

        return {

            sender:
            mean(values) / 60

            for sender, values
            in grouped.items()

        }

    def largest_session_by_starter(
        self,
        sessions
    ):

        result = {}

        for session in sessions:

            starter = session.starter

            if (

                starter not in result

                or

                session.message_count
                >
                result[
                    starter
                ].message_count

            ):

                result[
                    starter
                ] = session

        return result

    def longest_session_by_starter(
        self,
        sessions
    ):

        result = {}

        for session in sessions:

            starter = session.starter

            if (

                starter not in result

                or

                session.duration
                >
                result[
                    starter
                ].duration

            ):

                result[
                    starter
                ] = session

        return result