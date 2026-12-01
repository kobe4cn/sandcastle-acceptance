from __future__ import annotations

from ledger.acc_l1_9 import acc_l1_9


def test_acc_l1_9_returns_seven() -> None:
    assert acc_l1_9() == 7
