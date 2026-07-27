from dataclasses import dataclass


@dataclass
class Media:

    media_type: str
    uri: str

    creation_timestamp: int | None = None