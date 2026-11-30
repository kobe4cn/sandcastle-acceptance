from __future__ import annotations

from ledger.acc_c1 import acc_c1


def test_acc_c1_returns_seven() -> None:
    assert acc_c1() == 7
