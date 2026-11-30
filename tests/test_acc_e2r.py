from __future__ import annotations

from ledger.acc_e2r import acc_e2r


def test_acc_e2r_returns_seven() -> None:
    assert acc_e2r() == 7
