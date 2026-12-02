from __future__ import annotations

from ledger.acc_s2_15 import acc_s2_15


def test_acc_s2_15_returns_seven() -> None:
    assert acc_s2_15() == 7
