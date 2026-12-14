"""LEVEL: Beginner. Run: python 01_first_app.py   (add --serve to open it in a browser)"""
import sys

from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return "<h1>Hello Flask</h1>"


@app.route("/about")
def about():
    return "About this course"


client = app.test_client()               # calls routes without a browser
for url in ("/", "/about", "/missing"):
    print(url, client.get(url).status_code)

if "--serve" in sys.argv:
    app.run(debug=True)                  # http://127.0.0.1:5000

# TRY IT: add a /contact page.
