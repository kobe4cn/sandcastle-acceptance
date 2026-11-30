from __future__ import annotations

from ledger.acc_c2r import acc_c2r


def test_acc_c2r_returns_seven() -> None:
    assert acc_c2r() == 7
