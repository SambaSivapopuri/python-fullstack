"""Day 20 answers."""
from flask import Flask, request

def add_square(app):
    """Basic: /square/<n> (integer) returns {"result": n*n}."""
    @app.route("/square/<int:n>")
    def square(n):
        return {"result": n * n}

def add_sum(app):
    """Intermediate: /sum?a=1&b=2 returns {"sum": 3}; status 400 if a value is missing."""
    @app.route("/sum")
    def total():
        a, b = request.args.get("a", type=int), request.args.get("b", type=int)
        if a is None or b is None:
            return {"error": "a and b required"}, 400
        return {"sum": a + b}

def add_header(app):
    """Advanced: add header X-App: school to every response (use after_request)."""
    @app.after_request
    def stamp(response):
        response.headers["X-App"] = "school"
        return response

def get(setup, path):
    app = Flask(__name__)
    setup(app)
    return app.test_client().get(path)


def check(name, test):
    try:
        print("PASS" if test() else "FAIL", name)
    except NotImplementedError:
        print("TODO", name)
    except Exception as error:
        print("FAIL", name, "->", type(error).__name__, error)


check("add_square", lambda: get(add_square, "/square/5").get_json() == {"result": 25})
check("add_sum", lambda: get(add_sum, "/sum?a=1&b=2").get_json() == {"sum": 3} and get(add_sum, "/sum?a=1").status_code == 400)
check("add_header", lambda: get(add_header, "/none").headers.get("X-App") == "school")
