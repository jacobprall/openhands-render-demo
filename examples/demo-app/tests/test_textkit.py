from textkit import slugify, word_count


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


def test_slugify_transliterates_accents():
    assert slugify("Crème brûlée") == "creme-brulee"


def test_slugify_drops_untransliterable_characters():
    assert slugify("日本語 café") == "cafe"
