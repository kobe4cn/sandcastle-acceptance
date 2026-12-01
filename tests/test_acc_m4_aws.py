from __future__ import annotations

from ledger.acc_m4_aws import acc_m4_aws


def test_acc_m4_aws_returns_seven() -> None:
    assert acc_m4_aws() == 7
