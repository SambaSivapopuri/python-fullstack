"""LEVEL: Intermediate. Validate every field and return errors in one shape."""
import sys

from flask import Flask, request
from werkzeug.exceptions import HTTPException

app = Flask(__name__)


class ApiError(Exception):
    def __init__(self, message, status=400, fields=None):
        self.message, self.status, self.fields = message, status, fields or {}


@app.errorhandler(ApiError)
def api_error(e):
    return {"error": e.message, "fields": e.fields}, e.status


@app.errorhandler(HTTPException)
def http_error(e):
    return {"error": e.name, "fields": {}}, e.code


RULES = {
    "name": lambda v: isinstance(v, str) and 0 < len(v.strip()) <= 50,
    "age": lambda v: type(v) is int and 16 <= v <= 100,
    "email": lambda v: isinstance(v, str) and v.count("@") == 1,
}


@app.post("/students")
def create():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        raise ApiError("Send a JSON object")
    errors = {key: "invalid or missing" for key, ok in RULES.items() if not ok(data.get(key))}
    if errors:
        raise ApiError("Validation failed", 422, errors)
    return {key: data[key] for key in RULES}, 201      # ignore unknown fields


c = app.test_client()
print(c.post("/students", json={"name": "A", "age": 5}).json)
print(c.post("/students", json={"name": "A", "age": 20, "email": "a@b.com"}).status_code)
print(c.get("/students").json)

if "--serve" in sys.argv:
    app.run(debug=True)

# Libraries such as Pydantic and Marshmallow do this for larger projects.
# TRY IT: add a phone rule.
