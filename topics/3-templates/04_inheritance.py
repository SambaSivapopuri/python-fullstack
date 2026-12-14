"""LEVEL: Intermediate. One base layout, many pages."""
from jinja2 import DictLoader, Environment

files = {
    "base.html": """<html><head><title>{% block title %}School{% endblock %}</title></head>
<body>
{% include "nav.html" %}
{% block content %}{% endblock %}
<footer>{% block footer %}(c) School{% endblock %}</footer>
</body></html>""",
    "nav.html": "<nav>Home | Students</nav>",
    "students.html": """{% extends "base.html" %}
{% block title %}Students - {{ super() }}{% endblock %}
{% block content %}<ul>{% for n in names %}<li>{{ n }}</li>{% endfor %}</ul>{% endblock %}""",
}
env = Environment(loader=DictLoader(files))
print(env.get_template("students.html").render(names=["Asha", "Ravi"]))

# In Flask, put each entry above as a file inside the templates/ folder.
# TRY IT: add an about.html page that changes only title and content.
