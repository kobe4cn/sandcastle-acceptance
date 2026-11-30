from __future__ import annotations

from ledger.acc_d3 import acc_d3


def test_acc_d3_returns_seven() -> None:
    assert acc_d3() == 7
