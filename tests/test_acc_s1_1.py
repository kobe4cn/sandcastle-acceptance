from __future__ import annotations

from ledger.acc_s1_1 import acc_s1_1


def test_acc_s1_1_returns_seven() -> None:
    assert acc_s1_1() == 7
