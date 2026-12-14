"""Day 21: basic to advanced. Run: python levels.py"""
from flask import Flask, render_template_string
app = Flask(__name__)

with app.app_context():
    # Basic: show a value
    print(render_template_string("Hello {{ name }}", name="Asha"))
    # Intermediate: loop, condition and filter
    print(render_template_string(
        "{% for n in names %}{{ loop.index }}.{{ n|upper }} {% endfor %}", names=["a", "b"]))
    # Advanced: macro (a reusable piece) and automatic escaping
    print(render_template_string(
        "{% macro tag(t) %}<b>{{ t }}</b>{% endmacro %}{{ tag(x) }}", x="<script>"))
