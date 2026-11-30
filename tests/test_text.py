from __future__ import annotations

import pytest

from ledger.text import slugify


@pytest.mark.parametrize(
    "text, slug",
    [
        ("Food & Drink", "food-drink"),
        ("  --A--  ", "a"),
        ("", ""),
        ("Q3 2024", "q3-2024"),
        ("!!!", ""),
        ("Café", "caf"),
    ],
)
def test_slugify_collapses_non_ascii_alnum_runs_to_single_dash(text: str, slug: str) -> None:
    assert slugify(text) == slug
