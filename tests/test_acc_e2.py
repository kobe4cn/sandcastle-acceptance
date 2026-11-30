from __future__ import annotations

from ledger.acc_e2 import acc_e2


def test_acc_e2_returns_seven() -> None:
    assert acc_e2() == 7
