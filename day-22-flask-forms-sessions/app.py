import os
import secrets

from flask import Flask, redirect, render_template_string, request, session, url_for

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY") or secrets.token_hex(16)

PAGE = """
{% if session.name %}
  <h2>Welcome, {{ session.name }}</h2>
  <form method="post" action="{{ url_for('logout') }}"><button>Logout</button></form>
{% else %}
  <p style="color:red">{{ error }}</p>
  <form method="post">
    <input name="name" placeholder="Your name">
    <button>Login</button>
  </form>
{% endif %}
"""


@app.route("/", methods=["GET", "POST"])
def home():
    error = ""
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        if len(name) < 3:
            error = "Name needs at least 3 letters"
        else:
            session["name"] = name
            return redirect(url_for("home"))
    return render_template_string(PAGE, error=error)


@app.route("/logout", methods=["POST"])
def logout():
    session.clear()
    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)
