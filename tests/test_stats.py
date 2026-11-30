from __future__ import annotations

import pytest

from ledger.stats import median_amount


@pytest.mark.parametrize(
    "amounts, expected",
    [([], None), ([5], 5), ([1, 2], 2), ([3, 1, 2], 2), ([10, 40, 20, 30], 25)],
)
def test_median_amount_rounds_half_up_and_handles_empty(
    amounts: list[int], expected: int | None
) -> None:
    assert median_amount(amounts) == expected


def test_median_amount_does_not_mutate_input() -> None:
    amounts = [3, 1, 2]
    median_amount(amounts)
    assert amounts == [3, 1, 2]
