from __future__ import annotations

from ledger.acc_l1_6 import acc_l1_6


def test_acc_l1_6_returns_seven() -> None:
    assert acc_l1_6() == 7
