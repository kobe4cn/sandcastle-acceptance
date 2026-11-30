from __future__ import annotations

from ledger.acc_b2c import acc_b2c


def test_acc_b2c_returns_seven() -> None:
    assert acc_b2c() == 7
