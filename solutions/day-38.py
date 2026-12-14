"""Day 38 answers."""
from flask import Flask

def add_health(app):
    """Basic: GET /health returns {"status": "ok"}."""
    app.add_url_rule("/health", "health", lambda: {"status": "ok"})

def add_security(app):
    """Intermediate: every response has header X-Frame-Options: DENY."""
    @app.after_request
    def secure(response):
        response.headers["X-Frame-Options"] = "DENY"
        return response

def add_not_found(app):
    """Advanced: unknown URLs return JSON {"error": "not found"} with status 404."""
    app.register_error_handler(404, lambda e: ({"error": "not found"}, 404))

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


check("add_health", lambda: get(add_health, "/health").get_json() == {"status": "ok"})
check("add_security", lambda: get(add_security, "/x").headers.get("X-Frame-Options") == "DENY")
check("add_not_found", lambda: get(add_not_found, "/x").get_json() == {"error": "not found"})
