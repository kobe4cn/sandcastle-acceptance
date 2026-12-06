from __future__ import annotations


def test_main_broken_drill() -> None:
    # Acceptance drill (BR6): fails on purpose so the fallback full run on this branch opens main-broken.
    expected = int("2")
    assert expected == 1
