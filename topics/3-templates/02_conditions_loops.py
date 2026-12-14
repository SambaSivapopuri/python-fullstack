"""LEVEL: Beginner. if and for inside templates."""
from jinja2 import Environment

env = Environment(trim_blocks=True, lstrip_blocks=True)
page = env.from_string("""
{% for s in students %}
  {{ loop.index }}. {{ s.name }} -
  {%- if s.marks >= 75 %} Distinction
  {%- elif s.marks >= 40 %} Pass
  {%- else %} Fail
  {%- endif %}
  {% if loop.last %}(end of list){% endif %}

{% else %}
  No students.
{% endfor %}
""")
print(page.render(students=[{"name": "Asha", "marks": 90}, {"name": "Ravi", "marks": 30}]))
print(page.render(students=[]))

# TRY IT: show a multiplication table using a loop.
