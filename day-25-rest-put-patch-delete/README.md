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
