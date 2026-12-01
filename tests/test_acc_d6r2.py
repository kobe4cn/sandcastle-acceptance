from __future__ import annotations

from ledger.acc_d6r2 import acc_d6r2


def test_acc_d6r2_returns_seven() -> None:
    assert acc_d6r2() == 7
