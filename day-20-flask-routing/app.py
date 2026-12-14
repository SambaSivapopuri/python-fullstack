from flask import Flask, redirect, request, url_for

app = Flask(__name__)


@app.route("/")
def home():
    return "Try /greet/Asha, /square/7 or /search?q=python"


@app.route("/greet/<name>")
def greet(name):
    return {"message": f"Hello, {name}"}


@app.route("/square/<int:number>")
def square(number):
    return {"number": number, "square": number * number}


@app.route("/search")
def search():
    query = request.args.get("q", "")
    if not query:
        return {"error": "q is required"}, 400
    return {"you_searched": query}


@app.route("/start")
def start():
    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)
