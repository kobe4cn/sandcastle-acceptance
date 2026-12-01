from __future__ import annotations

from ledger.registry import NAMES


def test_names_contains_beta() -> None:
    assert "beta" in NAMES
