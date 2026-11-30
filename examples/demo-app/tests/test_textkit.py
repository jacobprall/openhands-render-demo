import pytest

from textkit import reading_time, slugify, word_count


def test_word_count_simple():
    assert word_count("the quick brown fox") == 4


def test_word_count_empty():
    assert word_count("   ") == 0


def test_word_count_hyphenated():
    assert word_count("state-of-the-art") == 1


def test_word_count_contraction():
    assert word_count("don't") == 1


def test_word_count_em_dash():
    assert word_count("yes—no") == 2


def test_slugify():
    assert slugify("Hello, World!") == "hello-world"


def test_reading_time_exactly_200_words():
    text = " ".join(["word"] * 200)
    assert reading_time(text) == 1


def test_reading_time_201_words():
    text = " ".join(["word"] * 201)
    assert reading_time(text) == 2


def test_reading_time_empty_text():
    assert reading_time("") == 0
    assert reading_time("   ") == 0


def test_reading_time_invalid_wpm_raises():
    with pytest.raises(ValueError):
        reading_time("some words here", wpm=0)
    with pytest.raises(ValueError):
        reading_time("some words here", wpm=-10)
