"""LEVEL: Advanced. Automated API tests and self-describing endpoints.
Run the tests:  pytest 08_testing_docs.py
"""
import sys

from flask import Flask, request

app = Flask(__name__)


@app.get("/add")
def add():
    """Add two integers: /add?a=1&b=2"""
    a, b = request.args.get("a", type=int), request.args.get("b", type=int)
    if a is None or b is None:
        return {"error": "a and b are required"}, 400
    return {"sum": a + b}


@app.get("/docs")
def docs():
    return {rule.rule: app.view_functions[rule.endpoint].__doc__
            for rule in app.url_map.iter_rules() if rule.endpoint != "static"}


def test_success():
    assert app.test_client().get("/add?a=2&b=3").json == {"sum": 5}


def test_missing_value():
    assert app.test_client().get("/add?a=2").status_code == 400


test_success()
test_missing_value()
print("Tests passed")
print(app.test_client().get("/docs").json)

if "--serve" in sys.argv:
    app.run(debug=True)

# The industry standard for API documentation is OpenAPI (Swagger). Postman can test by hand.
# TRY IT: add /multiply with two tests.
