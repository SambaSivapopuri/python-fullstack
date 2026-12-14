# Day 19: Flask Introduction and Setup

## Explanation
**Flask** is a small Python web framework. It handles HTTP so you can write the logic.

## Setup
```
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000

## Project structure
```
my_app/
  app.py            start of the application
  requirements.txt  packages needed
  templates/        HTML files
  static/           CSS, JavaScript, images
```

`debug=True` reloads on changes and shows errors. **Use it only while learning, never on a live server.**

## Practice
1. Add an `/about` page.
2. Add a `/contact` page with your details.

## Basic to advanced
1. **Learn:** run `python levels.py` and read [levels.py](levels.py).
2. **Practice:** complete [practice.py](practice.py), then run `python practice.py`.

| Level | Function | Task |
|---|---|---|
| Basic | `add_home` | add route / returning 'Welcome'. |
| Intermediate | `add_about` | add route /about returning JSON {"course": "Flask"}. |
| Advanced | `create_app` | factory that returns a new app with config APP_NAME and route /name showing it. |
