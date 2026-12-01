from __future__ import annotations

from ledger.acc_d5r2 import acc_d5r2


def test_acc_d5r2_returns_seven() -> None:
    assert acc_d5r2() == 7
