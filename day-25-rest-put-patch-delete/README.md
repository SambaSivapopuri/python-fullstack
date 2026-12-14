# Day 25: PUT, PATCH and DELETE

| Method | Meaning | Body |
|---|---|---|
| PUT | replace the whole item | all fields |
| PATCH | change part of the item | only changed fields |
| DELETE | remove the item | none, returns **204** |

## Run
```
pip install flask
python app.py
```
```
Invoke-RestMethod http://127.0.0.1:5000/students/1 -Method Patch -ContentType "application/json" -Body '{"course":"React"}'
Invoke-RestMethod http://127.0.0.1:5000/students/1 -Method Delete
```

## Practice
1. Send a PUT without `course`. What happens and why?
2. Add a "delete all" safeguard of your own design.

## Basic to advanced
1. **Learn:** run `python levels.py` and read [levels.py](levels.py).
2. **Practice:** complete [practice.py](practice.py), then run `python practice.py`.

| Level | Function | Task |
|---|---|---|
| Basic | `remove` | delete key from the dict; return 204 if it existed, else 404. |
| Intermediate | `patch` | return a NEW dict applying only changes whose keys are allowed. |
| Advanced | `put` | return (200, data) only if data has exactly the required keys, else (400, None). |
