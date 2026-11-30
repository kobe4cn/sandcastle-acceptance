"""Date helpers; calendar months are expressed as inclusive (first day, last day) pairs."""

from __future__ import annotations

import calendar
from datetime import date


def month_bounds(year: int, month: int) -> tuple[date, date]:
    """Return the first and last day of `month` in `year`; leap years are handled."""
    # Validate ourselves so the error message is ours, not calendar.IllegalMonthError's.
    if not 1 <= month <= 12:
        raise ValueError("month must be 1-12")
    last = calendar.monthrange(year, month)[1]
    return date(year, month, 1), date(year, month, last)
