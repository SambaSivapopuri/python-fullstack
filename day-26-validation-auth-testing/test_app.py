from app import app

client = app.test_client()
KEY = {"X-API-Key": app.config["API_KEY"]}


def test_needs_key():
    assert client.post("/students", json={"name": "Asha"}).status_code == 401


def test_bad_name():
    assert client.post("/students", json={"name": 5}, headers=KEY).status_code == 400


def test_created():
    response = client.post("/students", json={"name": " Asha "}, headers=KEY)
    assert response.status_code == 201
    assert response.get_json() == {"name": "Asha"}
