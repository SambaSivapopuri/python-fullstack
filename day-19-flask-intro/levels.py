"""Day 19: basic to advanced. Run: python levels.py"""
from flask import Blueprint, Flask

# Basic: an app with one route
app = Flask(__name__)

@app.route("/")
def home():
    return "Home"

# Intermediate: a blueprint groups related routes
admin = Blueprint("admin", __name__, url_prefix="/admin")

@admin.route("/")
def dashboard():
    return "Admin"

app.register_blueprint(admin)

# Advanced: application factory, one function that builds the app
def create_app(config=None):
    new_app = Flask(__name__)
    new_app.config.update(config or {})
    new_app.register_blueprint(admin)
    return new_app

# test_client() calls routes without starting a server
print(app.test_client().get("/").text, create_app().test_client().get("/admin/").text)
