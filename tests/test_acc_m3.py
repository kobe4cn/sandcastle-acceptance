from __future__ import annotations

from ledger.acc_m3 import acc_m3


def test_acc_m3_returns_seven() -> None:
    assert acc_m3() == 7
