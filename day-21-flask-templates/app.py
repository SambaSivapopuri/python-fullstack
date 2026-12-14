from flask import Flask, render_template

app = Flask(__name__)

STUDENTS = [{"name": "Asha", "marks": 88}, {"name": "Ravi", "marks": 35}]


@app.route("/")
def home():
    return render_template("index.html", students=STUDENTS)


if __name__ == "__main__":
    app.run(debug=True)
