from __future__ import annotations

from ledger.acc_s2_09 import acc_s2_09


def test_acc_s2_09_returns_seven() -> None:
    assert acc_s2_09() == 7
