"""LEVEL: Advanced. Macros (reusable pieces) and safety."""
from jinja2 import Environment

env = Environment(autoescape=True)       # Flask turns this on for .html files
form = env.from_string("""
{%- macro field(name, type='text', value='') -%}
<label>{{ name | title }} <input name="{{ name }}" type="{{ type }}" value="{{ value }}"></label>
{%- endmacro -%}
{{ field('username') }}
{{ field('password', 'password') }}""")
print(form.render())

# Escaping stops user text from running as code in the browser (XSS)
attack = "<script>alert(1)</script>"
print(env.from_string("{{ text }}").render(text=attack))
print(env.from_string("{{ text | safe }}").render(text="<b>only for text you trust</b>"))

# Never build the template itself from user input: render(user_input) lets them run code.

# TRY IT: write a macro that draws a card with a title and body.
