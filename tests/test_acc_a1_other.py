from __future__ import annotations

from ledger.acc_a1_other import acc_a1_other


def test_acc_a1_other_returns_seven() -> None:
    assert acc_a1_other() == 7
