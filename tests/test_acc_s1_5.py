from __future__ import annotations

from ledger.acc_s1_5 import acc_s1_5


def test_acc_s1_5_returns_seven() -> None:
    assert acc_s1_5() == 7
