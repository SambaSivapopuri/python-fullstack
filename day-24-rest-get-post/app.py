from flask import Flask, request

app = Flask(__name__)
students = [{"id": 1, "name": "Asha"}]


@app.get("/students")
def list_students():
    return students                 # Flask turns lists into JSON


@app.get("/students/<int:student_id>")
def get_student(student_id):
    for student in students:
        if student["id"] == student_id:
            return student
    return {"error": "Student not found"}, 404


@app.post("/students")
def create_student():
    data = request.get_json(silent=True)
    if not isinstance(data, dict) or not data.get("name"):
        return {"error": "name is required"}, 400
    student = {"id": max((s["id"] for s in students), default=0) + 1, "name": data["name"]}
    students.append(student)
    return student, 201


if __name__ == "__main__":
    app.run(debug=True)
