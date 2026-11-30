"""Text helpers; slugs keep only ASCII letters and digits so they are safe in URLs and file names."""

from __future__ import annotations

import re

_NON_ALNUM = re.compile(r"[^a-z0-9]+")


def slugify(name: str) -> str:
    """Lowercase `name`, turn each run of non-ASCII-alphanumerics into one `-`, trim `-` ends."""
    return _NON_ALNUM.sub("-", name.lower()).strip("-")
