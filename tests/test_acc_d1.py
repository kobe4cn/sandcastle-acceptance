from __future__ import annotations

from ledger.acc_d1 import acc_d1


def test_acc_d1_returns_seven() -> None:
    assert acc_d1() == 7
