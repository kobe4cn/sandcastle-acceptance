from __future__ import annotations

from ledger.acc_d6r0321 import acc_d6r0321


def test_acc_d6r0321_returns_seven() -> None:
    assert acc_d6r0321() == 7
