from __future__ import annotations

from ledger.acc_m4_mac import acc_m4_mac


def test_acc_m4_mac_returns_seven() -> None:
    assert acc_m4_mac() == 7
