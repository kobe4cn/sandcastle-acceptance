from __future__ import annotations

from ledger.acc_l1_7 import acc_l1_7


def test_acc_l1_7_returns_seven() -> None:
    assert acc_l1_7() == 7
