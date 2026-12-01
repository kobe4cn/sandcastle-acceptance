from __future__ import annotations

from ledger.acc_l1_3 import acc_l1_3


def test_acc_l1_3_returns_seven() -> None:
    assert acc_l1_3() == 7
