# Day 22: Forms, Validation, Sessions and Cookies

## Explanation
- A **form** sends user input with `POST`.
- **Validation:** check input on the server. Never trust the browser alone.
- **Cookie:** small data the browser stores and sends back.
- **Session:** data kept between requests. Flask stores it in a signed cookie: the user can read it but cannot change it. Never put passwords in it.
- `SECRET_KEY` signs the session. Keep it secret.

## Run
```
pip install flask
python app.py
```

## Note
Real applications also need **CSRF protection** on forms (for example with Flask-WTF).

## Practice
1. Add an age field that must be 18 or more.
2. Count page visits with a session.
