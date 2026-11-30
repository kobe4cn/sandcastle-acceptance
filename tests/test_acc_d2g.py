from __future__ import annotations

from ledger.acc_d2g import acc_d2g


def test_acc_d2g_returns_seven() -> None:
    assert acc_d2g() == 7
