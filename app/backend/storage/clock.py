"""
The clock every saved time and every "today" is read from: the real
time, or a clock a tool sets with use() (workflow/docs/05-decisions.md
#101).
"""

# Contents
#
# 1. The clock
#    - _current
#    - now()
#    - now_utc()
#    - as_text()
#    - use()

from collections.abc import Callable
from contextvars import ContextVar
from datetime import UTC, datetime

# 1. The clock

_current: ContextVar[Callable[[], datetime] | None] = ContextVar("clock", default=None)


def now() -> datetime:
    """The current moment, in UTC; the set clock's while one is set."""
    clock = _current.get()
    return clock() if clock else datetime.now(UTC)


def now_utc() -> str:
    """now() as text (as_text())."""
    return as_text(now())


def as_text(moment: datetime) -> str:
    """A moment as saved text, with its offset
    ("2026-09-25T18:27:51.305+00:00"), so it means the same moment on any
    machine."""
    return moment.isoformat(timespec="milliseconds")


def use(clock: Callable[[], datetime] | None) -> None:
    """Read the time from `clock` (None: the real time). For the tools in
    backend/seed/; the server never sets it."""
    _current.set(clock)
