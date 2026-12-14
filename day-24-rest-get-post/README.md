# Day 24: REST API with Flask: GET and POST

## Explanation
- **GET** reads data and changes nothing.
- **POST** creates data and returns **201** with the new item.

`request.get_json(silent=True)` reads the JSON body and gives `None` if it is invalid.

## Run
```
pip install flask
python app.py
```
In a second PowerShell window:
```
Invoke-RestMethod http://127.0.0.1:5000/students
Invoke-RestMethod http://127.0.0.1:5000/students -Method Post -ContentType "application/json" -Body '{"name":"Ravi"}'
```
You can also use Postman or the Thunder Client extension in VS Code.

The data is held in memory, so it resets when the server restarts. Days 27 and 28 add a database.

## Practice
1. Add filtering: `/students?name=asha`.
2. Require a `course` field.
