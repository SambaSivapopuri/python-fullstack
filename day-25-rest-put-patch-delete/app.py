from flask import Flask, abort, request

app = Flask(__name__)
students = {1: {"id": 1, "name": "Asha", "course": "Flask"}}
FIELDS = {"name", "course"}


def find(student_id):
    if student_id not in students:
        abort(404)
    return students[student_id]


def body():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        abort(400)
    return data


@app.put("/students/<int:student_id>")
def replace(student_id):
    find(student_id)
    data = body()
    if not FIELDS <= data.keys():
        return {"error": "name and course are required"}, 400
    students[student_id] = {"id": student_id, **{f: data[f] for f in FIELDS}}
    return students[student_id]


@app.patch("/students/<int:student_id>")
def update(student_id):
    student = find(student_id)
    student.update({k: v for k, v in body().items() if k in FIELDS})
    return student


@app.delete("/students/<int:student_id>")
def delete(student_id):
    find(student_id)
    del students[student_id]
    return "", 204


if __name__ == "__main__":
    app.run(debug=True)
