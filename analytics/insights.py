from analytics.statistics import StatisticsEngine
from analytics.session import SessionAnalyzer


class InsightsEngine:

    def __init__(self):

        self.statistics = StatisticsEngine()
        self.sessions = SessionAnalyzer()

    def participation_insight(self, conversation):

        percentages = (
            self.statistics.message_percentage_per_sender(
                conversation
            )
        )

        if len(percentages) < 2:
            return None

        ranked = sorted(
            percentages.items(),
            key=lambda item: item[1],
            reverse=True
        )

        first_sender, first_percentage = ranked[0]
        second_sender, second_percentage = ranked[1]

        difference = round(
            first_percentage - second_percentage,
            2
        )

        if difference < 5:

            return (
                f"Message volume was relatively balanced: "
                f"{first_sender} sent {first_percentage}% "
                f"of messages compared with "
                f"{second_sender}'s {second_percentage}%."
            )

        return (
            f"{first_sender} sent the majority of messages "
            f"({first_percentage}%), compared with "
            f"{second_sender}'s {second_percentage}%."
        )

    def message_style_insight(self, conversation):

        averages = (
            self.statistics.average_words_per_sender(
                conversation
            )
        )

        if len(averages) < 2:
            return None

        ranked = sorted(
            averages.items(),
            key=lambda item: item[1],
            reverse=True
        )

        first_sender, first_average = ranked[0]
        second_sender, second_average = ranked[1]

        difference = round(
            first_average - second_average,
            2
        )

        if difference < 0.5:

            return (
                "The two participants had fairly similar "
                "average message lengths."
            )

        return (
            f"{first_sender} averaged {first_average} words "
            f"per text message, compared with "
            f"{second_sender}'s {second_average}."
        )

    def session_start_insight(self, conversation):

        starts = (
            self.sessions.session_starts_per_participant(
                conversation
            )
        )

        if len(starts) < 2:
            return None

        ranked = sorted(
            starts.items(),
            key=lambda item: item[1],
            reverse=True
        )

        first_sender, first_count = ranked[0]
        second_sender, second_count = ranked[1]

        difference = first_count - second_count

        if difference == 0:

            return (
                "Both participants started the same "
                "number of conversation sessions."
            )

        return (
            f"{first_sender} started more conversation "
            f"sessions ({first_count}) than "
            f"{second_sender} ({second_count})."
        )

    def session_finish_insight(self, conversation):

        finishes = (
            self.sessions.session_finishes_per_participant(
                conversation
            )
        )

        if len(finishes) < 2:
            return None

        ranked = sorted(
            finishes.items(),
            key=lambda item: item[1],
            reverse=True
        )

        first_sender, first_count = ranked[0]
        second_sender, second_count = ranked[1]

        if first_count == second_count:

            return (
                "Both participants finished the same "
                "number of conversation sessions."
            )

        return (
            f"{first_sender} finished more conversation "
            f"sessions ({first_count}) than "
            f"{second_sender} ({second_count})."
        )


    def session_balance_insight(self, conversation):

        balance = (
            self.sessions.average_session_message_balance(
                conversation
            )
        )

        if len(balance) < 2:
            return None

        ranked = sorted(
            balance.items(),
            key=lambda item: item[1],
            reverse=True
        )

        first_sender, first_percentage = ranked[0]
        second_sender, second_percentage = ranked[1]

        difference = round(
            first_percentage - second_percentage,
            2
        )

        if difference < 5:

            return (
                "Message participation within sessions was "
                "relatively balanced on average."
            )

        return (
            f"Across detected conversation sessions, "
            f"{first_sender} contributed an average of "
            f"{first_percentage}% of messages, compared with "
            f"{second_sender}'s {second_percentage}%."
        )



    def intensity_insight(self, conversation):

        messages_per_minute = (
            self.sessions.average_messages_per_minute(
                conversation
            )
        )

        if messages_per_minute == 0:
            return None

        return (
            f"The conversation averaged "
            f"{messages_per_minute:.2f} messages per minute "
            f"across active conversation periods."
        )

    def generate_insights(self, conversation):

        insights = []

        methods = [
            self.participation_insight,
            self.message_style_insight,
            self.session_start_insight,
            self.session_finish_insight,
            self.session_balance_insight,
            self.intensity_insight,
        ]

        for method in methods:

            insight = method(conversation)

            if insight:
                insights.append(insight)

        return insights