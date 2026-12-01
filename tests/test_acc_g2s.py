from __future__ import annotations

from ledger.acc_g2s import acc_g2s


def test_acc_g2s_returns_seven() -> None:
    assert acc_g2s() == 7
