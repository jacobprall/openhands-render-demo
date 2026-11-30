"""Small text utilities."""

import math
import re

__all__ = ["slugify", "word_count", "reading_time"]


def word_count(text: str) -> int:
    """Count the words in text.

    Hyphens and apostrophes inside a word (e.g. "state-of-the-art",
    "don't") keep it as a single word. Other punctuation, including an
    em dash joining two words with no surrounding space ("yes—no"),
    separates words.
    """
    return len(re.findall(r"[A-Za-z0-9]+(?:['-][A-Za-z0-9]+)*", text))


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
