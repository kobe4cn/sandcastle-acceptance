from __future__ import annotations

from ledger.acc_l1_1 import acc_l1_1


def test_acc_l1_1_returns_seven() -> None:
    assert acc_l1_1() == 7
