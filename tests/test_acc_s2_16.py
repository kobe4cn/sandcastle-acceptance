from __future__ import annotations

from ledger.acc_s2_16 import acc_s2_16


def test_acc_s2_16_returns_seven() -> None:
    assert acc_s2_16() == 7
