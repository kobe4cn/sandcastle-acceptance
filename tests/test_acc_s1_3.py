from __future__ import annotations

from ledger.acc_s1_3 import acc_s1_3


def test_acc_s1_3_returns_seven() -> None:
    assert acc_s1_3() == 7
