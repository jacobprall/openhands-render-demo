"""Small text utilities."""

import math
import re

__all__ = ["slugify", "word_count", "reading_time"]


def word_count(text: str) -> int:
    """Count the words in text."""
    # Known bug (example issue 01): splits on every non-letter, so
    # "state-of-the-art" counts as four words and "don't" as two.
    return len([w for w in re.split(r"[^A-Za-z0-9]+", text) if w])


def reading_time(text: str, wpm: int = 200) -> int:
    """Estimate reading time for text, in whole minutes (rounded up).

    Returns 0 for empty text, otherwise a minimum of 1 minute.
    """
    if wpm <= 0:
        raise ValueError("wpm must be a positive integer")

    count = word_count(text)
    if count == 0:
        return 0
    return max(1, math.ceil(count / wpm))


def slugify(text: str) -> str:
    """Turn a title into a URL slug."""
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
