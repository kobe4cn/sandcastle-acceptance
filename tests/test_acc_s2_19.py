from __future__ import annotations

from ledger.acc_s2_19 import acc_s2_19


def test_acc_s2_19_returns_seven() -> None:
    assert acc_s2_19() == 7
