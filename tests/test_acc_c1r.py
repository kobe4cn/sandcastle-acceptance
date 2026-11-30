from __future__ import annotations

from ledger.acc_c1r import acc_c1r


def test_acc_c1r_returns_seven() -> None:
    assert acc_c1r() == 7
