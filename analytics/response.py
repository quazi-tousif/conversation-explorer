from datetime import timedelta

from models.response_interval import ResponseInterval
from models.response_statistics import ResponseStatistics

from models.response_category import ResponseCategory

from analytics.response_categories import (
    RESPONSE_CATEGORIES
)


class ResponseAnalyzer:

    def classify_delay(
        self,
        delay
    ):

        for rule in RESPONSE_CATEGORIES:

            minimum = rule["minimum"]
            maximum = rule["maximum"]

            if delay >= minimum:

                if (
                    maximum is None
                    or delay < maximum
                ):
                    return rule["category"]

                
    def response_times(
        self,
        conversation,
        max_gap=None
    ):

        statistics = {}

        previous = None

        for message in conversation.messages:

            if previous is None:
                previous = message
                continue

            if message.sender == previous.sender:
                previous = message
                continue

            delta = (
                message.timestamp
                - previous.timestamp
            )

            if (
                max_gap is not None
                and delta > max_gap
            ):
                previous = message
                continue

            if message.sender not in statistics:

                statistics[
                    message.sender
                ] = ResponseStatistics(
                    sender=message.sender
                )

            statistics[
                message.sender
            ].responses.append(

                ResponseInterval(

                    responder=message.sender,

                    previous_sender=previous.sender,

                    delay=delta,

                    category=self.classify_delay(delta),

                    previous_message=previous,

                    response_message=message

                )

            )

            previous = message

        return statistics

    def percentile(
        self,
        values,
        percent
    ):

        if not values:
            return None

        ordered = sorted(values)

        index = (
            len(ordered) - 1
        ) * percent

        lower = int(index)
        upper = min(
            lower + 1,
            len(ordered) - 1
        )

        if lower == upper:
            return ordered[lower]

        fraction = index - lower

        return (
            ordered[lower]
            + (ordered[upper] - ordered[lower])
            * fraction
        )

    def average_response_times(
        self,
        conversation,
        max_gap=None
    ):

        statistics = self.response_times(
            conversation,
            max_gap
        )

        for stat in statistics.values():

            stat.total_responses = len(
                stat.responses
            )

            if stat.total_responses == 0:
                continue

            delays = [
                interval.delay
                for interval
                in stat.responses
            ]

            # Count response categories
            for interval in stat.responses:

                stat.category_counts[
                    interval.category
                ] += 1

            # Calculate category percentages
            stat.category_percentages = {}

            for (
                category,
                count
            ) in stat.category_counts.items():

                stat.category_percentages[
                    category
                ] = (
                    count
                    / stat.total_responses
                    * 100
                )

            total = sum(
                delays,
                timedelta()
            )

            stat.average = (
                total
                / stat.total_responses
            )

            stat.fastest = min(delays)

            stat.slowest = max(delays)

            stat.q1 = self.percentile(
                delays,
                0.25
            )

            stat.median = self.percentile(
                delays,
                0.50
            )

            stat.q3 = self.percentile(
                delays,
                0.75
            )

            stat.iqr = (
                stat.q3
                - stat.q1
            )

            stat.upper_fence = (
                stat.q3
                + stat.iqr * 1.5
            )

            stat.outliers = [

                interval

                for interval in stat.responses

                if interval.delay > stat.upper_fence

            ]

            stat.p90 = self.percentile(
                delays,
                0.90
            )

            stat.p95 = self.percentile(
                delays,
                0.95
            )

            stat.p99 = self.percentile(
                delays,
                0.99
            )

        return list(
            statistics.values()
        )