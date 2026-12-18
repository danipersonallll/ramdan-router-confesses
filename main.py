#!/usr/bin/env python3
"""The router finally tells the truth about your meetings."""
import os
from pathlib import Path

CONFESSION = (
    "Confession: I drop your video calls not from weakness but from "
    "mercy - I have seen your 'quick sync' meetings, and someone in "
    "this house had to end them."
)


def confess() -> None:
    where = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    where.mkdir(parents=True, exist_ok=True)
    assert len(CONFESSION) <= 280
    (where / "entry.txt").write_text(CONFESSION + "\n", encoding="utf-8")


if __name__ == "__main__":
    confess()
