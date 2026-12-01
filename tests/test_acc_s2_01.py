from __future__ import annotations

from ledger.acc_s2_01 import acc_s2_01


def test_acc_s2_01_returns_seven() -> None:
    assert acc_s2_01() == 7
