import pytest

from mtp_lab8.reading import reading_minutes


@pytest.mark.parametrize(
    ("words", "wpm", "expected"), [(0, 200, 0), (200, 200, 1), (201, 200, 2), (801, 250, 4)]
)
def test_reading_minutes(words, wpm, expected):
    assert reading_minutes(words, wpm) == expected


@pytest.mark.parametrize(
    ("words", "wpm", "message"),
    [(-1, 200, "Число слов"), (10, 0, "Скорость чтения"), (10, -1, "Скорость чтения")],
)
def test_rejects_invalid_counts(words, wpm, message):
    with pytest.raises(ValueError, match=message):
        reading_minutes(words, wpm)
