"""LEVEL: Advanced. REST API backed by a database, with a duplicate (409) check."""
import sys

from flask import Flask, request
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.exc import IntegrityError

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
db = SQLAlchemy(app)


class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)

    def to_dict(self):                       # choose what leaves the server
        return {"id": self.id, "email": self.email}


with app.app_context():
    db.create_all()


@app.post("/users")
def create():
    data = request.get_json(silent=True)
    email = data.get("email") if isinstance(data, dict) else None
    if not isinstance(email, str) or "@" not in email:
        return {"error": "valid email required"}, 400
    user = User(email=email.lower())
    db.session.add(user)
    try:
        db.session.commit()
    except IntegrityError:
        db.session.rollback()
        return {"error": "email already used"}, 409
    return user.to_dict(), 201


@app.get("/users/<int:user_id>")
def get(user_id):
    return db.get_or_404(User, user_id).to_dict()


c = app.test_client()
print(c.post("/users", json={"email": "A@x.com"}).json)
print(c.post("/users", json={"email": "a@x.com"}).status_code, c.get("/users/99").status_code)

if "--serve" in sys.argv:
    app.run(debug=True)

# TRY IT: add PATCH and DELETE.
