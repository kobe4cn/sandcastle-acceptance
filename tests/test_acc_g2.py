from __future__ import annotations

from ledger.acc_g2 import acc_g2


def test_acc_g2_returns_seven() -> None:
    assert acc_g2() == 7
