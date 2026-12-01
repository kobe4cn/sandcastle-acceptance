from __future__ import annotations

from ledger.acc_s2_05 import acc_s2_05


def test_acc_s2_05_returns_seven() -> None:
    assert acc_s2_05() == 7
