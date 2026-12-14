"""LEVEL: Advanced. Token authentication and roles for APIs."""
import secrets
import sys
from functools import wraps

from flask import Flask, g, request
from itsdangerous import BadSignature, URLSafeTimedSerializer
from werkzeug.security import check_password_hash, generate_password_hash

app = Flask(__name__)
signer = URLSafeTimedSerializer(secrets.token_hex(32))
USERS = {"admin": (generate_password_hash("demo-password"), "admin")}   # demo only


@app.post("/login")
def login():
    data = request.get_json(silent=True) or {}
    record = USERS.get(data.get("username"))
    if not record or not check_password_hash(record[0], str(data.get("password", ""))):
        return {"error": "invalid credentials"}, 401
    return {"token": signer.dumps({"user": data["username"], "role": record[1]})}


def token_required(role):
    def decorator(view):
        @wraps(view)
        def wrapper(*args, **kwargs):
            token = request.headers.get("Authorization", "").removeprefix("Bearer ")
            try:
                g.user = signer.loads(token, max_age=900)      # 15 minutes
            except BadSignature:
                return {"error": "login required"}, 401
            if g.user["role"] != role:
                return {"error": "not allowed"}, 403
            return view(*args, **kwargs)
        return wrapper
    return decorator


@app.get("/reports")
@token_required("admin")
def reports():
    return {"for": g.user["user"]}


c = app.test_client()
token = c.post("/login", json={"username": "admin", "password": "demo-password"}).json["token"]
print(c.get("/reports").status_code, c.get("/reports", headers={"Authorization": f"Bearer {token}"}).json)

if "--serve" in sys.argv:
    app.run(debug=True)

# The token is signed, not encrypted: never put secrets inside it. JWT is the common standard.
# TRY IT: add a "student" user and check that /reports refuses them.
