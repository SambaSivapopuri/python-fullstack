"""Day 8 answers."""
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
        return self.side ** 2

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        """Intermediate: area of the circle, using 3.14159."""
        return 3.14159 * self.radius ** 2

def largest(shapes):
    """Advanced: return the shape with the biggest area (polymorphism)."""
    return max(shapes, key=lambda s: s.area())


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
