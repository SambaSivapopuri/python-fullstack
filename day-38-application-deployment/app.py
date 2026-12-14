import os

from flask import Flask

app = Flask(__name__)


@app.get("/health")
def health():
    """Hosting services call this to check that the app is alive."""
    return {"status": "ok"}


if __name__ == "__main__":
    from waitress import serve

    port = int(os.environ.get("PORT", 8000))
    print(f"Serving on http://localhost:{port}/health")
    serve(app, host="0.0.0.0", port=port)
