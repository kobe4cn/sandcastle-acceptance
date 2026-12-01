from __future__ import annotations

from ledger.acc_l1_10 import acc_l1_10


def test_acc_l1_10_returns_seven() -> None:
    assert acc_l1_10() == 7
