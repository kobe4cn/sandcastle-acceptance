from __future__ import annotations

from ledger.acc_s2_11 import acc_s2_11


def test_acc_s2_11_returns_seven() -> None:
    assert acc_s2_11() == 7
