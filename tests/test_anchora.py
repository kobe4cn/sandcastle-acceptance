from __future__ import annotations

from ledger.anchora import anchor_a


def test_anchor_a_returns_a() -> None:
    assert anchor_a() == "a"
