from __future__ import annotations

from ledger.acc_l1_11 import acc_l1_11


def test_acc_l1_11_returns_seven() -> None:
    assert acc_l1_11() == 7
