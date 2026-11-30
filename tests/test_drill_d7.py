from __future__ import annotations

from ledger.drill_d7 import drill_d7


def test_drill_d7_returns_seven() -> None:
    assert drill_d7() == 7
