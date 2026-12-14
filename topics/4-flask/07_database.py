"""LEVEL: Advanced. Flask with SQLAlchemy: models, relationship, pagination."""
import sys

from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
db = SQLAlchemy(app)


class Category(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), unique=True, nullable=False)
    products = db.relationship("Product", backref="category")


class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    category_id = db.Column(db.ForeignKey("category.id"), nullable=False)


with app.app_context():
    db.create_all()
    books = Category(name="Books")
    books.products = [Product(name=f"Book {i}") for i in range(1, 8)]
    db.session.add(books)
    db.session.commit()


@app.get("/products")
def products():
    page = db.paginate(db.select(Product).order_by(Product.id), per_page=3)
    return {"items": [f"{p.name} ({p.category.name})" for p in page.items], "pages": page.pages}


print(app.test_client().get("/products?page=2").json)

if "--serve" in sys.argv:
    app.run(debug=True)

# For schema changes in real projects use Flask-Migrate.
# TRY IT: add a route that creates a product.
