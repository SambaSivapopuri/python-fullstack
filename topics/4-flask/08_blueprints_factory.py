"""LEVEL: Advanced. Structure a large app: blueprints + application factory."""
import sys

from flask import Blueprint, Flask, current_app

students = Blueprint("students", __name__, url_prefix="/students")
courses = Blueprint("courses", __name__, url_prefix="/courses")


@students.get("/")
def list_students():
    return ["Asha", "Ravi"]


@courses.get("/")
def list_courses():
    return [current_app.config["COURSE"]]


class Config:
    COURSE = "Full Stack"


class TestConfig(Config):
    TESTING = True
    COURSE = "Testing"


def create_app(config=Config):
    app = Flask(__name__)
    app.config.from_object(config)
    app.register_blueprint(students)
    app.register_blueprint(courses)
    return app


client = create_app(TestConfig).test_client()
print(client.get("/students/").json, client.get("/courses/").json)

if "--serve" in sys.argv:
    create_app().run(debug=True)

# Typical layout:
#   app/__init__.py (create_app)  app/models.py  app/students/routes.py  config.py  run.py
# TRY IT: add a "teachers" blueprint.
