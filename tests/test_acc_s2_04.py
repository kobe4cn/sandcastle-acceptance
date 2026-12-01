from __future__ import annotations

from ledger.acc_s2_04 import acc_s2_04


def test_acc_s2_04_returns_seven() -> None:
    assert acc_s2_04() == 7
