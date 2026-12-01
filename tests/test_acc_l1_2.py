from __future__ import annotations

from ledger.acc_l1_2 import acc_l1_2


def test_acc_l1_2_returns_seven() -> None:
    assert acc_l1_2() == 7
