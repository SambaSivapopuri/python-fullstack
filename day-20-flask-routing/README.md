# Day 20: Routing, Views, Requests and Responses

## Explanation
- A **route** links a URL to a function.
- That function is the **view**.
- `request` holds what the client sent.
- Whatever you return becomes the response. A dict becomes JSON.

| Need | Code |
|---|---|
| Value in the path | `@app.route("/users/<int:user_id>")` |
| Query string `?q=abc` | `request.args.get("q")` |
| Form field | `request.form["name"]` |
| Set status code | `return "Created", 201` |

## Run
```
pip install flask
python app.py
```
Try `/greet/Asha`, `/square/7`, `/search?q=python`.

## Practice
1. Add `/add/<int:a>/<int:b>`.
2. Return 404 with a message for an unknown student id.

## Basic to advanced
1. **Learn:** run `python levels.py` and read [levels.py](levels.py).
2. **Practice:** complete [practice.py](practice.py), then run `python practice.py`.

| Level | Function | Task |
|---|---|---|
| Basic | `add_square` | /square/<n> (integer) returns {"result": n*n}. |
| Intermediate | `add_sum` | /sum?a=1&b=2 returns {"sum": 3}; status 400 if a value is missing. |
| Advanced | `add_header` | add header X-App: school to every response (use after_request). |
