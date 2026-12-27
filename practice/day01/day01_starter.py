"""Day 6 Warm-Up Check (Loops + Functions + Strings + Dicts) — Type and run this yourself!

Run with:
    python3 practice/day01/day01_starter.py
"""


def count_vowels(text: str) -> int:
    """Return the number of vowels (a, e, i, o, u), case-insensitive."""
    # TODO: write your solution here
    pass


def first_unique(nums: list[int]) -> int | None:
    """Return the first number that appears only once, or None."""
    # TODO: write your solution here
    pass


def word_freq(sentence: str) -> dict[str, int]:
    """Return a dict mapping each lowercase word to its count."""
    # TODO: write your solution here
    pass


if __name__ == "__main__":
    assert count_vowels("Hello World") == 3
    assert count_vowels("PYTHON") == 1
    assert first_unique([2, 3, 2, 4, 3, 5]) == 4
    assert first_unique([1, 1, 2, 2]) is None
    assert word_freq("Data data SQL python sql") == {"data": 2, "sql": 2, "python": 1}
    print("All Day 1 checks passed!")
