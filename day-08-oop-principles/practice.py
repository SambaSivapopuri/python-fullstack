"""Day 8 practice. Write the code, then run: python practice.py
Every line should say PASS."""
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self): ...
    def describe(self):
        return f"{type(self).__name__} {self.area():.2f}"

class Square(Shape):
    def __init__(self, side):
        self.side = side
    def area(self):
        """Basic: area of the square."""
        raise NotImplementedError("write your code here")

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        """Intermediate: area of the circle, using 3.14159."""
        raise NotImplementedError("write your code here")

def largest(shapes):
    """Advanced: return the shape with the biggest area (polymorphism)."""
    raise NotImplementedError("write your code here")


def check(name, test):
    try:
        print("PASS" if test() else "FAIL", name)
    except NotImplementedError:
        print("TODO", name)
    except Exception as error:
        print("FAIL", name, "->", type(error).__name__, error)


check("Square.area", lambda: Square(3).area() == 9)
check("Circle.area", lambda: round(Circle(1).area(), 2) == 3.14)
check("largest", lambda: largest([Square(2), Circle(5), Square(3)]).describe() == "Circle 78.54")
