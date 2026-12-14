import os

from flask import Flask, abort, request
from werkzeug.exceptions import HTTPException

app = Flask(__name__)
# The default is for classroom use only. Set API_KEY in real deployments.
app.config["API_KEY"] = os.environ.get("API_KEY", "classroom-key")


@app.errorhandler(HTTPException)
def handle_error(error):
    return {"error": error.description}, error.code


@app.post("/students")
def create_student():
    if request.headers.get("X-API-Key") != app.config["API_KEY"]:
        abort(401, "Missing or wrong API key")
    data = request.get_json(silent=True)
    name = data.get("name") if isinstance(data, dict) else None
    if not isinstance(name, str) or not name.strip():
        abort(400, "name must be a non-empty text")
    return {"name": name.strip()}, 201


if __name__ == "__main__":
    app.run(debug=True)
