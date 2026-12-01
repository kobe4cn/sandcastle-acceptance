from __future__ import annotations

from ledger.acc_m1_mac import acc_m1_mac


def test_acc_m1_mac_returns_seven() -> None:
    assert acc_m1_mac() == 7
