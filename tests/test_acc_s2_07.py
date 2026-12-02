from __future__ import annotations

from ledger.acc_s2_07 import acc_s2_07


def test_acc_s2_07_returns_seven() -> None:
    assert acc_s2_07() == 7
