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
