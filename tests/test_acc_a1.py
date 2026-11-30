from __future__ import annotations

from ledger.acc_a1 import acc_a1


def test_acc_a1_returns_seven() -> None:
    assert acc_a1() == 7
