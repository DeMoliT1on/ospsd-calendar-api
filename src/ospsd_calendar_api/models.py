"""Provider-agnostic event data model."""

from dataclasses import dataclass
from datetime import datetime


@dataclass
class Event:
    """
    Provider-agnostic calendar event.

    All datetime fields MUST be timezone-aware. Naive datetimes will raise
    a ``ValueError`` on construction. If no timezone is known, use UTC.

    Attributes:
        id:          Provider-assigned unique identifier.
        title:       Human-readable event title.
        start_time:  Timezone-aware start time (inclusive).
        end_time:    Timezone-aware end time (exclusive).
        description: Optional free-text body.
        location:    Optional location string.

    """

    id: str
    title: str
    start_time: datetime  # tz-aware
    end_time: datetime    # tz-aware
    description: str | None = None
    location: str | None = None

    def __post_init__(self) -> None:
        """Validate that event datetimes are timezone-aware after initialization."""
        if self.start_time.tzinfo is None:
            msg = "start_time must be timezone-aware"
            raise ValueError(msg)
        if self.end_time.tzinfo is None:
            msg = "end_time must be timezone-aware"
            raise ValueError(msg)
