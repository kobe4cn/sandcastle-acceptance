from __future__ import annotations

from ledger.drill_d1 import drill_d1


def test_drill_d1_returns_one() -> None:
    assert drill_d1() == 1
