"""LEVEL: Beginner. A template is text with blanks. Needs: pip install flask (includes Jinja2)."""
from jinja2 import Template

print(Template("Hello {{ name }}!").render(name="Asha"))
print(Template("{{ a }} + {{ b }} = {{ a + b }}").render(a=2, b=3))

student = {"name": "Ravi", "marks": [80, 90]}
print(Template("{{ s.name }} scored {{ s.marks[0] }}").render(s=student))
print(Template("City: {{ city | default('unknown') }}").render())
print(Template("{# this comment never appears #}{% set total = 5 * 4 %}Total {{ total }}").render())

# TRY IT: render a greeting with your name and course.
