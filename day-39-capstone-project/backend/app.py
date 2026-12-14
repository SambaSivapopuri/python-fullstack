import os
import secrets
from functools import wraps

from flask import Flask, abort, g, request
from flask_sqlalchemy import SQLAlchemy
from itsdangerous import BadSignature, URLSafeTimedSerializer
from werkzeug.exceptions import HTTPException
from werkzeug.security import check_password_hash, generate_password_hash

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY") or secrets.token_hex(32)
app.config["SQLALCHEMY_DATABASE_URI"] = os.environ.get("DATABASE_URL", "sqlite:///tasks.db")
db = SQLAlchemy(app)


class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)


class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    done = db.Column(db.Boolean, nullable=False, default=False)
    user_id = db.Column(db.ForeignKey("user.id"), nullable=False)

    def to_dict(self):
        return {"id": self.id, "title": self.title, "done": self.done}


with app.app_context():
    db.create_all()


@app.errorhandler(HTTPException)
def handle_error(error):
    return {"error": error.description}, error.code


def serializer():
    return URLSafeTimedSerializer(app.config["SECRET_KEY"])


def json_body():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        abort(400, "A JSON object is required")
    return data


def text(data, key, limit):
    value = data.get(key)
    if not isinstance(value, str) or not value.strip() or len(value) > limit:
        abort(400, f"{key} is required (maximum {limit} characters)")
    return value.strip()


def login_required(view):
    @wraps(view)
    def wrapper(*args, **kwargs):
        token = request.headers.get("Authorization", "").removeprefix("Bearer ")
        try:
            g.user_id = serializer().loads(token, max_age=3600)
        except BadSignature:
            abort(401, "Login required")
        return view(*args, **kwargs)
    return wrapper


def own_task(task_id):
    task = db.session.get(Task, task_id)
    if task is None or task.user_id != g.user_id:
        abort(404, "Task not found")
    return task


@app.post("/api/register")
def register():
    data = json_body()
    username = text(data, "username", 50)
    password = text(data, "password", 100)
    if len(password) < 8:
        abort(400, "Password needs at least 8 characters")
    if db.session.scalar(db.select(User).filter_by(username=username)):
        abort(409, "Username taken")
    db.session.add(User(username=username, password_hash=generate_password_hash(password)))
    db.session.commit()
    return {"username": username}, 201


@app.post("/api/login")
def login():
    data = json_body()
    username = text(data, "username", 50)
    password = text(data, "password", 100)
    user = db.session.scalar(db.select(User).filter_by(username=username))
    if user is None or not check_password_hash(user.password_hash, password):
        abort(401, "Invalid username or password")
    return {"token": serializer().dumps(user.id)}


@app.get("/api/tasks")
@login_required
def list_tasks():
    query = db.select(Task).filter_by(user_id=g.user_id).order_by(Task.id)
    return [task.to_dict() for task in db.session.scalars(query)]


@app.post("/api/tasks")
@login_required
def add_task():
    task = Task(title=text(json_body(), "title", 200), user_id=g.user_id)
    db.session.add(task)
    db.session.commit()
    return task.to_dict(), 201


@app.patch("/api/tasks/<int:task_id>")
@login_required
def update_task(task_id):
    task = own_task(task_id)
    done = json_body().get("done")
    if not isinstance(done, bool):
        abort(400, "done must be true or false")
    task.done = done
    db.session.commit()
    return task.to_dict()


@app.delete("/api/tasks/<int:task_id>")
@login_required
def delete_task(task_id):
    db.session.delete(own_task(task_id))
    db.session.commit()
    return "", 204


if __name__ == "__main__":
    app.run(debug=os.environ.get("DEBUG") == "true")
