"""LEVEL: Advanced. Session login, hashed passwords, protected and admin pages."""
import secrets
import sys
from functools import wraps

from flask import Flask, abort, request, session
from werkzeug.security import check_password_hash, generate_password_hash

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)
app.config.update(SESSION_COOKIE_HTTPONLY=True, SESSION_COOKIE_SAMESITE="Lax")

# Demo accounts only. A real app stores users in a database.
USERS = {
    "asha": {"hash": generate_password_hash("student-pass"), "role": "student"},
    "admin": {"hash": generate_password_hash("admin-pass"), "role": "admin"},
}


def login_required(role=None):
    def decorator(view):
        @wraps(view)
        def wrapper(*args, **kwargs):
            user = USERS.get(session.get("user"))
            if user is None:
                abort(401)
            if role and user["role"] != role:
                abort(403)
            return view(*args, **kwargs)
        return wrapper
    return decorator


@app.post("/login")
def login():
    user = USERS.get(request.form.get("username"))
    if not user or not check_password_hash(user["hash"], request.form.get("password", "")):
        abort(401)
    session.clear()
    session["user"] = request.form["username"]
    return "Logged in"


@app.get("/profile")
@login_required()
def profile():
    return session["user"]


@app.get("/admin")
@login_required(role="admin")
def admin():
    return "Admin area"


client = app.test_client()
print("before login", client.get("/profile").status_code)
client.post("/login", data={"username": "asha", "password": "student-pass"})
print("profile", client.get("/profile").text, "| admin", client.get("/admin").status_code)

if "--serve" in sys.argv:
    app.run(debug=True)

# TRY IT: add a /logout route.
