from __future__ import annotations

from ledger.acc_c2 import acc_c2


def test_acc_c2_returns_seven() -> None:
    assert acc_c2() == 7
