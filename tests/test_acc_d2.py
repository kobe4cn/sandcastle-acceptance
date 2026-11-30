from __future__ import annotations

from ledger.acc_d2 import acc_d2


def test_acc_d2_returns_seven() -> None:
    assert acc_d2() == 7
