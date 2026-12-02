from __future__ import annotations

from ledger.acc_s2_14 import acc_s2_14


def test_acc_s2_14_returns_seven() -> None:
    assert acc_s2_14() == 7
