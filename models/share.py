from dataclasses import dataclass, field


@dataclass
class Share:

    platform: str = "Unknown"

    url: str | None = None

    title: str | None = None

    creator: str | None = None

    raw_data: dict = field(
        default_factory=dict
    )