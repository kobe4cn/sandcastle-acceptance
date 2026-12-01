from __future__ import annotations

from ledger.acc_a2 import acc_a2


def test_acc_a2_returns_seven() -> None:
    assert acc_a2() == 7
