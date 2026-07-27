from collections import Counter


class ActivityAnalyzer:

    def messages_by_hour(self, conversation):

        hours = Counter()

        for message in conversation.messages:
            hours[message.timestamp.hour] += 1

        return dict(sorted(hours.items()))

    def messages_by_weekday(self, conversation):

        weekdays = Counter()

        names = [
            "Monday",
            "Tuesday",
            "Wednesday",
            "Thursday",
            "Friday",
            "Saturday",
            "Sunday"
        ]

        for message in conversation.messages:
            weekday = names[
                message.timestamp.weekday()
            ]
            weekdays[weekday] += 1

        return weekdays

    def messages_by_month(self, conversation):

        months = Counter()

        for message in conversation.messages:

            month = message.timestamp.strftime(
                "%Y-%m"
            )

            months[month] += 1

        return dict(sorted(months.items()))

    def messages_by_year(self, conversation):

        years = Counter()

        for message in conversation.messages:
            years[message.timestamp.year] += 1

        return dict(sorted(years.items()))


    def busiest_hour(self, conversation):

        hours = self.messages_by_hour(conversation)

        return max(
            hours,
            key=hours.get
        )

    def busiest_weekday(self, conversation):

        weekdays = self.messages_by_weekday(
            conversation
        )

        return max(
            weekdays,
            key=weekdays.get
        )

    def busiest_month(self, conversation):

        months = self.messages_by_month(
            conversation
        )

        return max(
            months,
            key=months.get
        )