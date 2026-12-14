from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
db = SQLAlchemy(app)


class Department(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), unique=True, nullable=False)
    students = db.relationship("Student", back_populates="department")


class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), nullable=False)
    department_id = db.Column(db.ForeignKey("department.id"), nullable=False)
    department = db.relationship("Department", back_populates="students")


with app.app_context():
    db.create_all()

    cse = Department(name="CSE")
    cse.students = [Student(name="Asha"), Student(name="Ravi")]
    db.session.add(cse)                                 # Create
    db.session.commit()

    print([s.name for s in cse.students])               # Read

    asha = db.session.scalar(db.select(Student).filter_by(name="Asha"))
    asha.name = "Asha K"                                # Update
    db.session.commit()
    print(asha.name, "->", asha.department.name)

    db.session.delete(asha)                             # Delete
    db.session.commit()
    print(db.session.scalar(db.select(db.func.count(Student.id))), "student left")
