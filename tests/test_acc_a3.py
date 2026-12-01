from __future__ import annotations

from ledger.acc_a3 import acc_a3


def test_acc_a3_returns_seven() -> None:
    assert acc_a3() == 7
