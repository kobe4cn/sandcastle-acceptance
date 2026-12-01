from __future__ import annotations

from ledger.acc_d5r import acc_d5r


def test_acc_d5r_returns_seven() -> None:
    assert acc_d5r() == 7
