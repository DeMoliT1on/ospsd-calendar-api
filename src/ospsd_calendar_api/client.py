"""Abstract calendar client"""

from abc import ABC, abstractmethod
from datetime import datetime

from ospsd_calendar_api.exceptions import CalendarOperationError, EventNotFoundError
from ospsd_calendar_api.models import Event


class CalendarClient(ABC):
    """
    Abstract base class that every calendar vertical implementation must satisfy.

    **Datetime contract**: all ``datetime`` parameters must be timezone-aware.
    Implementations should reject naive datetimes by raising ``ValueError``.

    **Error contract**:

    - Raise :exc:`~ospsd_calendar_api.exceptions.EventNotFoundError` when an
      event ID does not exist.
    - Raise :exc:`~ospsd_calendar_api.exceptions.CalendarOperationError` for
      any other provider-level failure (network error, auth error, etc.).
    """

    @abstractmethod
    def list_events(self, start: datetime, end: datetime) -> list[Event]:
        """
        Return all events whose ``start_time`` falls within ``[start, end)``.

        Args:
            start: Inclusive lower bound (tz-aware).
            end:   Exclusive upper bound (tz-aware).

        Returns:
            A list of :class:`~ospsd_calendar_api.models.Event` objects ordered
            by ``start_time`` ascending.  Returns an empty list if no events
            exist in the range.

        Raises:
            CalendarOperationError: If the provider request fails.
        """
        ...

    @abstractmethod
    def get_event(self, event_id: str) -> Event:
        """
        Fetch a single event by its provider-issued ID.

        Args:
            event_id: The provider's unique identifier for the event.

        Returns:
            The matching :class:`~ospsd_calendar_api.models.Event`.

        Raises:
            EventNotFoundError:     If no event with that ID exists.
            CalendarOperationError: If the provider request fails.
        """
        ...

    @abstractmethod
    def create_event(
        self,
        title: str,
        start_time: datetime,
        end_time: datetime,
        description: str = "",
        location: str | None = None,
    ) -> Event:
        """
        Create a new calendar event.

        Args:
            title:       Display name of the event.
            start_time:       Start time (tz-aware).
            end_time:         End time (tz-aware).
            description: Optional body text.
            location:    Optional location string.

        Returns:
            The newly created :class:`~ospsd_calendar_api.models.Event`,
            including its provider-assigned ID.

        Raises:
            CalendarOperationError: If the provider request fails.
        """
        ...

    @abstractmethod
    def update_event(
        self,
        event_id: str,
        *,
        title: str | None = None,
        start_time: datetime | None = None,
        end_time: datetime | None = None,
        description: str | None = None,
        location: str | None = None,
    ) -> Event:
        """
        Update fields on an existing event.

        Only the provided parameters will be updated. Parameters set to ``None``
        are treated as "not provided" and will leave the corresponding field unchanged.
        At least one updatable field must be provided.

        Args:
            event_id: The provider's unique identifier for the event.
            title: New title for the event.
            start_time: New start time for the event.
            end_time: New end time for the event.
            description: New description for the event.
            location: New location for the event.

        Returns:
            The updated :class:`~ospsd_calendar_api.models.Event` reflecting
            the new state.

        Raises:
            EventNotFoundError:     If no event with that ID exists.
            CalendarOperationError: If the provider request fails.
        """
        ...

    @abstractmethod
    def delete_event(self, event_id: str) -> None:
        """
        Delete an event by ID.

        Args:
            event_id: The provider's unique identifier for the event.

        Raises:
            EventNotFoundError:     If no event with that ID exists.
            CalendarOperationError: If the provider request fails.
        """
        ...

