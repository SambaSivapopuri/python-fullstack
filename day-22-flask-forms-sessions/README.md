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

## Basic to advanced
1. **Learn:** run `python levels.py` and read [levels.py](levels.py).
2. **Practice:** complete [practice.py](practice.py), then run `python practice.py`.

| Level | Function | Task |
|---|---|---|
| Basic | `validate` | form is a dict. Return a list of errors: 'name required', 'age must be 18+'. |
| Intermediate | `add_register` | POST /register returns 'ok' if validate passes, else status 400. |
| Advanced | `add_cart` | POST /cart with form field item; keep a list in the session and return {"items": [...]}. |
