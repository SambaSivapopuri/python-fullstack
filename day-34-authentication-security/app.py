import os
import secrets

from flask import Flask, request
from itsdangerous import BadSignature, URLSafeTimedSerializer
from werkzeug.security import check_password_hash, generate_password_hash

app = Flask(__name__)
serializer = URLSafeTimedSerializer(os.environ.get("SECRET_KEY") or secrets.token_hex(32))
users = {}                                   # username -> password hash


def credentials():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return "", ""
    return str(data.get("username", "")).strip(), str(data.get("password", ""))


@app.post("/register")
def register():
    username, password = credentials()
    if not username or len(password) < 8:
        return {"error": "username and a password of 8+ characters required"}, 400
    if username in users:
        return {"error": "username taken"}, 409
    users[username] = generate_password_hash(password)
    return {"username": username}, 201


@app.post("/login")
def login():
    username, password = credentials()
    if username not in users or not check_password_hash(users[username], password):
        return {"error": "invalid username or password"}, 401
    return {"token": serializer.dumps(username)}


@app.get("/profile")
def profile():
    token = request.headers.get("Authorization", "").removeprefix("Bearer ")
    try:
        username = serializer.loads(token, max_age=3600)
    except BadSignature:                     # also covers expired tokens
        return {"error": "login required"}, 401
    return {"username": username}


if __name__ == "__main__":
    app.run(debug=True)
