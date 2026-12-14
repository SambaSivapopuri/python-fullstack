# Day 21: Templates, Jinja2 and Static Files

## Explanation
A **template** is HTML with blanks that Python fills in. Flask uses **Jinja2**.

| Syntax | Purpose |
|---|---|
| `{{ name }}` | show a value |
| `{% for x in items %}` | loop |
| `{% if marks > 40 %}` | condition |
| `{% extends "base.html" %}` | reuse a layout |

Templates go in `templates/`, CSS and images in `static/`.

## Run
```
pip install flask
python app.py
```

## Practice
1. Add an "about" page that extends `base.html`.
2. Show marks in a table and colour failures red.
