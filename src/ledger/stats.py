"""Statistics over integer cent amounts."""

from __future__ import annotations


def median_amount(amounts: list[int]) -> int | None:
    """Median in cents, half up for even lengths, e.g. median_amount([1, 2]) == 2."""
    if not amounts:
        return None
    s = sorted(amounts)
    n = len(s)
    if n % 2 == 1:
        return s[n // 2]
    # Integer half-up rounding; built-in round() is banker's rounding. Amounts are always > 0.
    return (s[n // 2 - 1] + s[n // 2] + 1) // 2
