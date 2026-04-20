# ospsd-calendar-api

Shared abstract calendar API for the OSPSD calendar vertical — **Teams 5, 11, and 12**.

This repository contains **only abstract definitions** — no implementation code.  
Every team in the calendar vertical implements this contract in their own repository.

## Package layout

```
src/
└── ospsd_calendar_api/
    ├── __init__.py      # Public re-exports
    ├── client.py        # CalendarClient ABC
    ├── exceptions.py    # CalendarError hierarchy
    ├── models.py        # Event dataclass
    └── py.typed         # PEP 561 marker
```

## Public API

### `Event` (dataclass)

Provider-agnostic calendar event. All `datetime` fields **must be timezone-aware** — a `ValueError` is raised otherwise.

```python
from ospsd_calendar_api import Event
from datetime import datetime
from zoneinfo import ZoneInfo

event = Event(
    id="abc-123",
    title="Team sync",
    start_time=datetime(2024, 6, 1, 9, 0, tzinfo=ZoneInfo("UTC")),
    end_time=datetime(2024, 6, 1, 10, 0, tzinfo=ZoneInfo("UTC")),
    description="Weekly stand-up",   # optional
    location="Zoom",                 # optional
)
```

### `CalendarClient` (ABC)

Every team's implementation must subclass `CalendarClient` and implement all five methods:

| Method                                           | Description |
|--------------------------------------------------|---|
| `list_events(start, end)`                        | Events with `start_time` in `[start, end)`, ordered by `start_time` |
| `get_event(event_id)`                            | Fetch one event by provider ID |
| `create_event(title, start_time, end_time, ...)` | Create and return a new event |
| `update_event(event_id, title, start_time, ...)` | Partial update by field name |
| `delete_event(event_id)`                         | Delete by ID |

### Exceptions

```
CalendarError               ← base
├── EventNotFoundError      ← raised when event ID does not exist
└── CalendarOperationError  ← raised for auth / network / provider failures
```

## Adding as a dependency

```bash
uv add git+https://github.com/DeMoliT1on/ospsd-calendar-api
```

Then in your code:

```python
from ospsd_calendar_api import CalendarClient, Event, EventNotFoundError, CalendarOperationError
```

## Contributing

All three calendar teams are contributors to this repository.  
Submit a PR and get at least one approval from a member of a **different** team before merging.  
Only modify abstract definitions — no implementation code belongs here.
