from __future__ import annotations

from ledger.anchorb import anchor_b


def test_anchor_b_returns_b() -> None:
    assert anchor_b() == "b"
