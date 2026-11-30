from __future__ import annotations

from datetime import date

import pytest

from ledger.dates import month_bounds


@pytest.mark.parametrize(
    "year, month, expected",
    [
        (2024, 2, (date(2024, 2, 1), date(2024, 2, 29))),
        (2023, 2, (date(2023, 2, 1), date(2023, 2, 28))),
        (2023, 12, (date(2023, 12, 1), date(2023, 12, 31))),
        (2024, 1, (date(2024, 1, 1), date(2024, 1, 31))),
        (2024, 4, (date(2024, 4, 1), date(2024, 4, 30))),
    ],
)
def test_month_bounds_returns_first_and_last_day(
    year: int, month: int, expected: tuple[date, date]
) -> None:
    assert month_bounds(year, month) == expected


@pytest.mark.parametrize("month", [0, 13, -1])
def test_month_bounds_rejects_month_outside_1_to_12(month: int) -> None:
    with pytest.raises(ValueError, match=r"^month must be 1-12$"):
        month_bounds(2024, month)
