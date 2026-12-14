"""LEVEL: Intermediate. Pages from templates. Real projects use templates/ and static/ folders."""
import sys

from flask import Flask, render_template
from jinja2 import DictLoader

app = Flask(__name__)
app.jinja_loader = DictLoader({         # stands in for the templates/ folder
    "base.html": "<title>{% block title %}{% endblock %}</title>{% block body %}{% endblock %}",
    "list.html": "{% extends 'base.html' %}{% block title %}Students{% endblock %}"
                 "{% block body %}{% for s in students %}<p>{{ s }}</p>{% endfor %}{% endblock %}",
})


@app.context_processor
def shared():                             # available in every template
    return {"college": "Tech College"}


@app.template_filter("shout")
def shout(text):
    return text.upper() + "!"


@app.get("/")
def home():
    return render_template("list.html", students=["Asha", "Ravi"])


print(app.test_client().get("/").text)

if "--serve" in sys.argv:
    app.run(debug=True)

# TRY IT: move the templates into real files and add static/style.css.
