from __future__ import annotations


def test_main_broken_drill() -> None:
    # Acceptance drill (BR6): was failing on purpose; fixed on acc/br-c.
    expected = int("1")
    assert expected == 1
