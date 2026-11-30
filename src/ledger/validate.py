"""Validation helpers for user-supplied names such as categories."""

from __future__ import annotations

import unicodedata

MAX_CATEGORY_LEN = 40


def is_valid_category(name: str) -> bool:
    """True if the stripped name is 1-40 chars with no control chars: "Groceries" -> True."""
    stripped = name.strip()
    if not 1 <= len(stripped) <= MAX_CATEGORY_LEN:
        return False
    # Cc only: isprintable() would also reject NBSP and other non-ASCII spaces.
    return all(unicodedata.category(c) != "Cc" for c in stripped)
