from __future__ import annotations

from ledger.acc_b3c import acc_b3c


def test_acc_b3c_returns_seven() -> None:
    assert acc_b3c() == 7
