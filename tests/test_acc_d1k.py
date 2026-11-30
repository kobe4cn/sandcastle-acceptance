from __future__ import annotations

from ledger.acc_d1k import acc_d1k


def test_acc_d1k_returns_seven() -> None:
    assert acc_d1k() == 7
