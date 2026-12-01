from __future__ import annotations

from ledger.acc_l1_5 import acc_l1_5


def test_acc_l1_5_returns_seven() -> None:
    assert acc_l1_5() == 7
