from __future__ import annotations

from ledger.acc_d5 import acc_d5


def test_acc_d5_returns_seven() -> None:
    assert acc_d5() == 7
