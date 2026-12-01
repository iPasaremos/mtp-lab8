"""Команда reading-time, устанавливаемая из проекта Poetry."""

import argparse

from mtp_lab8.reading import reading_minutes


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="reading-time", description="Рассчитать время чтения в целых минутах."
    )
    parser.add_argument("words", type=int, help="количество слов")
    parser.add_argument("--wpm", type=int, default=200, help="слов в минуту (по умолчанию 200)")
    args = parser.parse_args()
    try:
        minutes = reading_minutes(args.words, args.wpm)
    except ValueError as error:
        parser.error(str(error))

    print(f"Время чтения (мин): {minutes}")
