from __future__ import annotations

from ledger.acc_m2 import acc_m2


def test_acc_m2_returns_seven() -> None:
    assert acc_m2() == 7
