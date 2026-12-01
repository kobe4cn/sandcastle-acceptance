from __future__ import annotations

from ledger.acc_m1_aws import acc_m1_aws


def test_acc_m1_aws_returns_seven() -> None:
    assert acc_m1_aws() == 7
