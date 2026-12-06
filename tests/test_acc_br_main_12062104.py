"""Tests for the acc_br_main_12062104 acceptance drill helper."""

from __future__ import annotations

from ledger.acc_br_main_12062104 import acc_br_main_12062104


def test_acc_br_main_12062104_returns_seven() -> None:
    assert acc_br_main_12062104() == 7
