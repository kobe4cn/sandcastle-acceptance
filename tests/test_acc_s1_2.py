from __future__ import annotations

from ledger.acc_s1_2 import acc_s1_2


def test_acc_s1_2_returns_seven() -> None:
    assert acc_s1_2() == 7
