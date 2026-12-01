from __future__ import annotations

from ledger.acc_l1_12 import acc_l1_12


def test_acc_l1_12_returns_seven() -> None:
    assert acc_l1_12() == 7
