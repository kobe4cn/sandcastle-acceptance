from __future__ import annotations

from ledger.acc_a1_me import acc_a1_me


def test_acc_a1_me_returns_seven() -> None:
    assert acc_a1_me() == 7
