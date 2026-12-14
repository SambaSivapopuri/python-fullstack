"""Day 5 answers."""
def average(*numbers):
    """Basic: average of any number of values; 0 when there are none."""
    return sum(numbers) / len(numbers) if numbers else 0

def flatten(data):
    """Intermediate: use recursion. [1, [2, [3]]] -> [1, 2, 3]"""
    result = []
    for item in data:
        result.extend(flatten(item) if isinstance(item, list) else [item])
    return result

def make_counter():
    """Advanced: return a function that gives 1, 2, 3... on each call (closure with nonlocal)."""
    count = 0
    def next_value():
        nonlocal count
        count += 1
        return count
    return next_value

def _two_counters():
    a, b = make_counter(), make_counter()
    return (a(), a(), b()) == (1, 2, 1)


def check(name, test):
    try:
        print("PASS" if test() else "FAIL", name)
    except NotImplementedError:
        print("TODO", name)
    except Exception as error:
        print("FAIL", name, "->", type(error).__name__, error)


check("average", lambda: average(2, 4, 6) == 4 and average() == 0)
check("flatten", lambda: flatten([1, [2, [3, []]], 4]) == [1, 2, 3, 4])
check("make_counter", _two_counters)
