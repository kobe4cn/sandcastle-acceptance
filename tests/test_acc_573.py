"""Tests for the acc_573 acceptance drill helper."""

from __future__ import annotations

from ledger.acc_573 import acc_573


def test_acc_573_returns_seven() -> None:
    assert acc_573() == 7
