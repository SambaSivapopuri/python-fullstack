"""LEVEL: Advanced. API versions, CORS and a simple rate limit."""
import sys
import time
from collections import defaultdict, deque

from flask import Blueprint, Flask, request

v1 = Blueprint("v1", __name__, url_prefix="/api/v1")
v2 = Blueprint("v2", __name__, url_prefix="/api/v2")


@v1.get("/user")
def user_v1():
    return {"name": "Asha Kumar"}


@v2.get("/user")
def user_v2():                             # new shape, old clients keep working
    return {"first": "Asha", "last": "Kumar"}


app = Flask(__name__)
app.register_blueprint(v1)
app.register_blueprint(v2)
hits = defaultdict(deque)
LIMIT, WINDOW = 3, 60


@app.before_request
def rate_limit():
    now, recent = time.monotonic(), hits[request.remote_addr]
    while recent and now - recent[0] > WINDOW:
        recent.popleft()
    if len(recent) >= LIMIT:
        return {"error": "too many requests"}, 429
    recent.append(now)


@app.after_request
def cors(response):
    if request.headers.get("Origin") == "http://localhost:5173":
        response.headers["Access-Control-Allow-Origin"] = "http://localhost:5173"
        response.headers["Access-Control-Allow-Headers"] = "Content-Type, Authorization"
    return response


c = app.test_client()
print(c.get("/api/v1/user").json, c.get("/api/v2/user").json)
print([c.get("/api/v1/user").status_code for _ in range(3)])

if "--serve" in sys.argv:
    app.run(debug=True)

# This limiter is for learning: it resets on restart. Use Flask-Limiter and flask-cors in real apps.
# TRY IT: add a Retry-After header to the 429 response.
