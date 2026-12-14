"""LEVEL: Intermediate. Filters change values; tests check them."""
from jinja2 import Environment

env = Environment()


def show(template, **data):
    print(env.from_string(template).render(**data))


show("{{ 'asha kumar' | title }} / {{ '  x ' | trim }} / {{ 'abc' | upper }}")
show("{{ items | join(', ') }} ({{ items | length }})", items=["a", "b"])
show("{{ nums | sum }} {{ nums | max }} {{ nums | sort | list }}", nums=[3, 1, 2])
show("{{ 3.14159 | round(2) }} {{ 'long sentence here' | truncate(10, True, '...', 0) }}")
show("{{ people | map(attribute='name') | join(', ') }}", people=[{"name": "A"}, {"name": "B"}])
show("{{ people | selectattr('age', 'ge', 18) | map(attribute='name') | list }}",
     people=[{"name": "A", "age": 20}, {"name": "B", "age": 15}])
show("{% if x is defined and x is even %}even{% endif %}", x=4)

# Your own filter
env.filters["rupees"] = lambda value: f"Rs. {value:,.2f}"
show("{{ 125000 | rupees }}")

# TRY IT: write a filter that hides all but the last 4 digits of a phone number.
