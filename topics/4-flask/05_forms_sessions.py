"""LEVEL: Intermediate. Forms, validation, flash messages, sessions, CSRF."""
import secrets
import sys

from flask import Flask, abort, flash, redirect, render_template_string, request, session, url_for

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)

PAGE = """
{% for message in get_flashed_messages() %}<p>{{ message }}</p>{% endfor %}
<form method="post">
  <input type="hidden" name="csrf" value="{{ session.csrf }}">
  <input name="name"><button>Join</button>
</form>
"""


@app.route("/", methods=["GET", "POST"])
def join():
    session.setdefault("csrf", secrets.token_hex(16))
    if request.method == "POST":
        if not secrets.compare_digest(request.form.get("csrf", ""), session["csrf"]):
            abort(400)                   # blocks forms sent from other sites
        name = request.form.get("name", "").strip()
        flash(f"Welcome {name}" if name else "Name is required")
        return redirect(url_for("join"))  # Post/Redirect/Get: no double submit
    return render_template_string(PAGE)


client = app.test_client()
client.get("/")
with client.session_transaction() as data:
    token = data["csrf"]
print(client.post("/", data={"name": "Asha", "csrf": token}, follow_redirects=True).text)
print("without token:", client.post("/", data={"name": "x"}).status_code)

if "--serve" in sys.argv:
    app.run(debug=True)

# In real projects use Flask-WTF for forms and CSRF.
# TRY IT: add an email field with validation.
