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

## Basic to advanced
1. **Learn:** run `python levels.py` and read [levels.py](levels.py).
2. **Practice:** complete [practice.py](practice.py), then run `python practice.py`.

| Level | Function | Task |
|---|---|---|
| Basic | `greeting` | template text that shows  Hello <name>!  for the variable name. |
| Intermediate | `item_list` | template that renders <li>item</li> for every value in items, nothing else. |
| Advanced | `result` | show 'Pass' if marks >= 40 else 'Fail', followed by the name in capitals: 'Pass ASHA'. |
