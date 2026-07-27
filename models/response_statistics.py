from dataclasses import dataclass, field
from datetime import timedelta

from models.response_interval import ResponseInterval

from collections import Counter

@dataclass
class ResponseStatistics:

    sender: str

    responses: list[ResponseInterval] = field(
        default_factory=list
    )

    average: timedelta | None = None

    median: timedelta | None = None

    q1: timedelta | None = None

    q3: timedelta | None = None

    iqr: timedelta | None = None

    upper_fence: timedelta | None = None

    p90: timedelta | None = None

    p95: timedelta | None = None

    p99: timedelta | None = None

    fastest: timedelta | None = None

    slowest: timedelta | None = None

    outliers: list[ResponseInterval] = field(
        default_factory=list
    )

    category_counts: Counter = field(
        default_factory=Counter
    )

    total_responses: int = 0

    category_percentages: dict = field(
        default_factory=dict
    )