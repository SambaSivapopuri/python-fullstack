"""Day 2 answers."""
def area(length, width):
    """Basic: return the area of a rectangle."""
    return length * width

def to_hours_minutes(total_minutes):
    """Intermediate: 130 -> '2h 10m'"""
    return f"{total_minutes // 60}h {total_minutes % 60}m"

def is_leap(year):
    """Advanced: leap year rule using only and / or / not."""
    return year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)


def check(name, test):
    try:
        print("PASS" if test() else "FAIL", name)
    except NotImplementedError:
        print("TODO", name)
    except Exception as error:
        print("FAIL", name, "->", type(error).__name__, error)


check("area", lambda: area(4, 5) == 20)
check("to_hours_minutes", lambda: to_hours_minutes(130) == "2h 10m" and to_hours_minutes(45) == "0h 45m")
check("is_leap", lambda: [is_leap(y) for y in (2000, 1900, 2024, 2025)] == [True, False, True, False])
