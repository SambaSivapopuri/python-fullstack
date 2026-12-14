"""Day 7 practice. Write the code, then run: python practice.py
Every line should say PASS."""
class Rectangle:
    def __init__(self, width, height):
        """Basic: store width and height."""
        raise NotImplementedError("write your code here")

    def area(self):
        """Intermediate: return the area."""
        raise NotImplementedError("write your code here")

    def __eq__(self, other):
        """Advanced: two rectangles are equal when their areas are equal."""
        raise NotImplementedError("write your code here")


def check(name, test):
    try:
        print("PASS" if test() else "FAIL", name)
    except NotImplementedError:
        print("TODO", name)
    except Exception as error:
        print("FAIL", name, "->", type(error).__name__, error)


check("__init__", lambda: Rectangle(2, 3).width == 2)
check("area", lambda: Rectangle(2, 3).area() == 6)
check("__eq__", lambda: Rectangle(2, 6) == Rectangle(3, 4) and Rectangle(1, 1) != Rectangle(2, 2))
