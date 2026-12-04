"""Tests for the acc_570_sig acceptance drill helper."""

from __future__ import annotations

from ledger.acc_570_sig import acc_570_sig


def test_acc_570_sig_returns_seven() -> None:
    assert acc_570_sig() == 7
