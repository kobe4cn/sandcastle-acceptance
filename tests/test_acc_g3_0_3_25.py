from __future__ import annotations

from ledger.acc_g3_0_3_25 import acc_g3_0_3_25


def test_acc_g3_0_3_25_returns_seven() -> None:
    assert acc_g3_0_3_25() == 7
