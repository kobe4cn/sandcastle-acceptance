from __future__ import annotations

from ledger.acc_d4r import acc_d4r


def test_acc_d4r_returns_seven() -> None:
    assert acc_d4r() == 7
