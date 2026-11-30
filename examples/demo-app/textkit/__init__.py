"""Small text utilities."""

import re
import unicodedata

__all__ = ["slugify", "word_count"]


def word_count(text: str) -> int:
    """Count the words in text.

    Hyphens and apostrophes inside a word (e.g. "state-of-the-art",
    "don't") keep it as a single word. Other punctuation, including an
    em dash joining two words with no surrounding space ("yes—no"),
    separates words.
    """
    return len(re.findall(r"[A-Za-z0-9]+(?:['-][A-Za-z0-9]+)*", text))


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
