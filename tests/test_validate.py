from __future__ import annotations

import pytest

from ledger.validate import is_valid_category


@pytest.mark.parametrize(
    "name, expected",
    [
        ("", False),
        ("   ", False),
        ("\t \n", False),
        ("a" * 41, False),
        ("a" * 40, True),
        (" " + "a" * 40, True),
        ("Gro\tceries", False),
        ("Groceries", True),
    ],
)
def test_is_valid_category_checks_length_and_control_chars(name: str, expected: bool) -> None:
    assert is_valid_category(name) is expected
