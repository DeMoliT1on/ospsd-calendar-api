"""
Public export surface for ``ospsd_calendar_api``.

Import everything consumers need directly from this top-level package::

    from ospsd_calendar_api import CalendarClient, Event, CalendarError
"""

from ospsd_calendar_api.client import CalendarClient as CalendarClient
from ospsd_calendar_api.exceptions import CalendarError as CalendarError
from ospsd_calendar_api.exceptions import CalendarOperationError as CalendarOperationError
from ospsd_calendar_api.exceptions import EventNotFoundError as EventNotFoundError
from ospsd_calendar_api.models import Event as Event
