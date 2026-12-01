import pytest
from fastapi.testclient import TestClient

from mtp_lab8.api import app


def test_health_and_reading_time():
    with TestClient(app) as client:
        assert client.get("/health").json() == {"status": "ok"}
        response = client.get("/reading-time", params={"words": 801, "wpm": 250})
        assert response.status_code == 200
        assert response.json() == {"words": 801, "words_per_minute": 250, "minutes": 4}


@pytest.mark.parametrize(
    "params", [{}, {"words": -1}, {"words": "много"}, {"words": 1, "wpm": 0}]
)
def test_rejects_invalid_query(params):
    with TestClient(app) as client:
        assert client.get("/reading-time", params=params).status_code == 422
