import pytest

from app import app, discount


def test_discount():
    assert discount(200, 10) == 180


def test_invalid_percent():
    with pytest.raises(ValueError):
        discount(200, 150)


def test_api():
    client = app.test_client()
    assert client.get("/discount?price=100&percent=50").get_json() == {"final": 50.0}
    assert client.get("/discount").status_code == 400
