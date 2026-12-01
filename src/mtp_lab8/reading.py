"""Расчёт времени чтения для API и командной строки."""


def reading_minutes(words: int, words_per_minute: int = 200) -> int:
    """Возвращает длительность чтения в целых минутах с округлением вверх."""
    if words < 0:
        raise ValueError("Число слов должно быть неотрицательным.")
    if words_per_minute <= 0:
        raise ValueError("Скорость чтения должна быть положительной.")

    return (words + words_per_minute - 1) // words_per_minute
