"""Anchor I359new: a trivial function for exercising the delivery pipeline."""

# The ticket fixes this module name (capital I); ruff's N999 rejects it, so silence it here only.
# ruff: noqa: N999

from __future__ import annotations


def anchor() -> str:
    return "a"
