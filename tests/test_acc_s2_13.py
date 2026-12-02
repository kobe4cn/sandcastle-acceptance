from __future__ import annotations

from ledger.acc_s2_13 import acc_s2_13


def test_acc_s2_13_returns_seven() -> None:
    assert acc_s2_13() == 7
