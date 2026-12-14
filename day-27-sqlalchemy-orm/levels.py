"""Day 27: basic to advanced. Run: python levels.py"""
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
db = SQLAlchemy(app)

# Basic: a model is a table
class Item(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    price = db.Column(db.Float, default=0)

with app.app_context():
    db.create_all()
    db.session.add_all([Item(name="Pen", price=10), Item(name="Bag", price=500)])
    db.session.commit()

    # Intermediate: filter and sort
    query = db.select(Item).where(Item.price > 100).order_by(Item.name)
    print([i.name for i in db.session.scalars(query)])

    # Advanced: see the SQL, and aggregate
    print(query)
    print(db.session.scalar(db.select(db.func.sum(Item.price))))
