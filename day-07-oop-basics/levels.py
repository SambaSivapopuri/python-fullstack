"""Day 7: basic to advanced. Run: python levels.py"""
# Basic: class and object
class Dog:
    def __init__(self, name):
        self.name = name
    def bark(self):
        return f"{self.name} says woof"
print(Dog("Tommy").bark())

# Intermediate: class attribute and __str__
class Book:
    count = 0
    def __init__(self, title):
        self.title = title
        Book.count += 1
    def __str__(self):
        return f"Book: {self.title}"
print(Book("Python"), Book.count)

# Advanced: dataclass and classmethod
from dataclasses import dataclass

@dataclass
class Point:
    x: int
    y: int
    @classmethod
    def from_text(cls, text):
        return cls(*map(int, text.split(",")))
print(Point.from_text("3,4"), Point(3, 4) == Point(3, 4))
