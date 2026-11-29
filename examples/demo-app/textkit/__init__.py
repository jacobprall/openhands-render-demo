"""Small text utilities."""

import re
import unicodedata

__all__ = ["slugify", "word_count"]


def word_count(text: str) -> int:
    """Count the words in text."""
    # Known bug (example issue 01): splits on every non-letter, so
    # "state-of-the-art" counts as four words and "don't" as two.
    return len([w for w in re.split(r"[^A-Za-z0-9]+", text) if w])


def _transliterate(text: str) -> str:
    """Strip accents from Latin letters, e.g. "é" -> "e".

    Characters with no ASCII equivalent are dropped.
    """
    normalized = unicodedata.normalize("NFKD", text)
    return normalized.encode("ascii", "ignore").decode("ascii")


def slugify(text: str) -> str:
    """Turn a title into a URL slug."""
    text = _transliterate(text)
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
