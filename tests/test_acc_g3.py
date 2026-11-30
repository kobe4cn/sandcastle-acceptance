from __future__ import annotations

from ledger.acc_g3 import acc_g3


def test_acc_g3_returns_seven() -> None:
    assert acc_g3() == 7
