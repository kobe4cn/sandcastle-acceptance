from __future__ import annotations

from ledger.acc_d5b import acc_d5b


def test_acc_d5b_returns_seven() -> None:
    assert acc_d5b() == 7
