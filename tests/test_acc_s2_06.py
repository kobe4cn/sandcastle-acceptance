from __future__ import annotations

from ledger.acc_s2_06 import acc_s2_06


def test_acc_s2_06_returns_seven() -> None:
    assert acc_s2_06() == 7
