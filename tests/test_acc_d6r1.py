from __future__ import annotations

from ledger.acc_d6r1 import acc_d6r1


def test_acc_d6r1_returns_seven() -> None:
    assert acc_d6r1() == 7
