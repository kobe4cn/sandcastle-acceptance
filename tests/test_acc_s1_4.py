from __future__ import annotations

from ledger.acc_s1_4 import acc_s1_4


def test_acc_s1_4_returns_seven() -> None:
    assert acc_s1_4() == 7
