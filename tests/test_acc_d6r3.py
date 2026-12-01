from __future__ import annotations

from ledger.acc_d6r3 import acc_d6r3


def test_acc_d6r3_returns_seven() -> None:
    assert acc_d6r3() == 7
