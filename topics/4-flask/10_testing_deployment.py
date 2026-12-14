"""LEVEL: Advanced. Test with pytest, then serve in production.
Run the tests:  pytest 10_testing_deployment.py
"""
import os
import sys

from flask import Flask


def create_app(testing=False):
    app = Flask(__name__)
    app.config["TESTING"] = testing
    app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev-only")

    @app.get("/health")
    def health():
        return {"status": "ok"}

    return app


def test_health():
    response = create_app(testing=True).test_client().get("/health")
    assert response.status_code == 200
    assert response.json == {"status": "ok"}


test_health()
print("Test passed")

if "--serve" in sys.argv:
    from waitress import serve            # pip install waitress

    serve(create_app(), port=int(os.environ.get("PORT", 8000)))

# Production: debug off, strong SECRET_KEY, HTTPS, a real server (gunicorn or waitress).
# TRY IT: write a test for a URL that does not exist.
