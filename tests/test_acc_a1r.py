from __future__ import annotations

from ledger.acc_a1r import acc_a1r


def test_acc_a1r_returns_seven() -> None:
    assert acc_a1r() == 7
