"""HTTP-интерфейс сервиса расчёта времени чтения."""

from typing import Annotated

from fastapi import FastAPI, Query
from pydantic import BaseModel

from mtp_lab8.reading import reading_minutes


class ReadingTime(BaseModel):
    words: int
    words_per_minute: int
    minutes: int


app = FastAPI(title="Время чтения", version="0.1.0")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/reading-time")
def estimate(
    words: Annotated[int, Query(ge=0, description="Количество слов")],
    wpm: Annotated[int, Query(gt=0, description="Слов в минуту")] = 200,
) -> ReadingTime:
    return ReadingTime(
        words=words,
        words_per_minute=wpm,
        minutes=reading_minutes(words, wpm),
    )
