from __future__ import annotations

from ledger.anchor_I359old import anchor


def test_anchor_returns_a() -> None:
    assert anchor() == "a"
