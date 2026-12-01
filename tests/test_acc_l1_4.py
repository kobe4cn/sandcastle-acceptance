from __future__ import annotations

from ledger.acc_l1_4 import acc_l1_4


def test_acc_l1_4_returns_seven() -> None:
    assert acc_l1_4() == 7
