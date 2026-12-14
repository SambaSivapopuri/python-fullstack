"""Day 3 answers."""
def grade(marks):
    """Basic: 90+ 'A', 75+ 'B', 40+ 'C', otherwise 'F'."""
    if marks >= 90:
        return "A"
    if marks >= 75:
        return "B"
    return "C" if marks >= 40 else "F"

def pyramid(rows):
    """Intermediate: return a list of lines of a star pyramid, e.g. 2 -> [' *', '***']"""
    return [" " * (rows - i) + "*" * (2 * i - 1) for i in range(1, rows + 1)]

def primes_up_to(limit):
    """Advanced: return all prime numbers up to and including limit."""
    return [n for n in range(2, limit + 1) if all(n % d for d in range(2, int(n ** 0.5) + 1))]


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
