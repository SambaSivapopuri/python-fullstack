"""Day 3 practice. Write the code, then run: python practice.py
Every line should say PASS."""
def grade(marks):
    """Basic: 90+ 'A', 75+ 'B', 40+ 'C', otherwise 'F'."""
    raise NotImplementedError("write your code here")

def pyramid(rows):
    """Intermediate: return a list of lines of a star pyramid, e.g. 2 -> [' *', '***']"""
    raise NotImplementedError("write your code here")

def primes_up_to(limit):
    """Advanced: return all prime numbers up to and including limit."""
    raise NotImplementedError("write your code here")


def check(name, test):
    try:
        print("PASS" if test() else "FAIL", name)
    except NotImplementedError:
        print("TODO", name)
    except Exception as error:
        print("FAIL", name, "->", type(error).__name__, error)


check("grade", lambda: [grade(m) for m in (95, 75, 40, 10)] == ["A", "B", "C", "F"])
check("pyramid", lambda: pyramid(3) == ["  *", " ***", "*****"])
check("primes_up_to", lambda: primes_up_to(20) == [2, 3, 5, 7, 11, 13, 17, 19] and primes_up_to(1) == [])
