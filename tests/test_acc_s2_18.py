from __future__ import annotations

from ledger.acc_s2_18 import acc_s2_18


def test_acc_s2_18_returns_seven() -> None:
    assert acc_s2_18() == 7
