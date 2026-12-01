from __future__ import annotations

from ledger.acc_a4 import acc_a4


def test_acc_a4_returns_seven() -> None:
    assert acc_a4() == 7
