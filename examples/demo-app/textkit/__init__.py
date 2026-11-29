"""Small text utilities."""

import re

__all__ = ["slugify", "word_count"]


def word_count(text: str) -> int:
    """Count the words in text.

    Hyphens and apostrophes inside a word (e.g. "state-of-the-art",
    "don't") keep it as a single word. Other punctuation, including an
    em dash joining two words with no surrounding space ("yes—no"),
    separates words.
    """
    return len(re.findall(r"[A-Za-z0-9]+(?:['-][A-Za-z0-9]+)*", text))


def slugify(text: str) -> str:
    """Turn a title into a URL slug."""
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
