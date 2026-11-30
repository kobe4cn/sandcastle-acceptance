from __future__ import annotations

from ledger.drill_d6 import drill_d6


def test_drill_d6_returns_six() -> None:
    assert drill_d6() == 6
