from __future__ import annotations

from ledger.acc_s2_10 import acc_s2_10


def test_acc_s2_10_returns_seven() -> None:
    assert acc_s2_10() == 7
