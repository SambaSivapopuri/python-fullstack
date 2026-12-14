"""Day 28: basic to advanced. Run: python levels.py"""
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
db = SQLAlchemy(app)

# Advanced piece: the linking table for many-to-many
enrolled = db.Table("enrolled",
    db.Column("student_id", db.ForeignKey("student.id"), primary_key=True),
    db.Column("course_id", db.ForeignKey("course.id"), primary_key=True))

class Course(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(50))

class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50))
    courses = db.relationship(Course, secondary=enrolled, backref="students")

with app.app_context():
    db.create_all()
    sql = Course(title="SQL")
    # Basic: create with a relationship
    db.session.add(Student(name="Asha", courses=[sql, Course(title="React")]))
    db.session.commit()
    # Intermediate: walk the relationship both ways
    print([s.name for s in sql.students])
    # Advanced: join query
    print(db.session.scalars(db.select(Student.name).join(Student.courses).where(Course.title == "SQL")).all())
