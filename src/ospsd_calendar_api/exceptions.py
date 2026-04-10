"""Exceptions for the ospsd-calendar-api shared contract."""


class CalendarError(Exception):
    """Base exception for all calendar vertical errors."""


class EventNotFoundError(CalendarError):
    """Raised when a requested event does not exist."""


class CalendarOperationError(CalendarError):
    """Raised when a calendar operation fails (auth errors, API errors, etc.)."""
