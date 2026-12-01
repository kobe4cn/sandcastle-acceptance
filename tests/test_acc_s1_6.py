from __future__ import annotations

from ledger.acc_s1_6 import acc_s1_6


def test_acc_s1_6_returns_seven() -> None:
    assert acc_s1_6() == 7
