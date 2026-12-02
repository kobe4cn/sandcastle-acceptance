from __future__ import annotations

from ledger.acc_s2_12 import acc_s2_12


def test_acc_s2_12_returns_seven() -> None:
    assert acc_s2_12() == 7
