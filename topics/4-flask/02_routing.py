"""LEVEL: Beginner. Variable routes, converters, methods, url_for."""
import sys

from flask import Flask, redirect, request, url_for

app = Flask(__name__)


@app.route("/user/<name>")
def user(name):
    return f"User {name}"


@app.route("/item/<int:item_id>")
def item(item_id):
    return f"Item {item_id}"


@app.route("/file/<path:name>")
def file(name):
    return name


@app.route("/login", methods=["GET", "POST"])
def login():
    return "Submitted" if request.method == "POST" else "Show form"


@app.route("/go")
def go():
    return redirect(url_for("item", item_id=7))     # never hard-code URLs


client = app.test_client()
for url in ("/user/asha", "/item/5", "/item/abc", "/file/a/b.txt", "/login", "/go"):
    response = client.get(url)
    print(url, response.status_code, response.headers.get("Location", response.text[:20]))
print("POST", client.post("/login").text)

if "--serve" in sys.argv:
    app.run(debug=True)

# TRY IT: add /multiply/<int:a>/<int:b>.
