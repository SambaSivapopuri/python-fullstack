"""Day 5: basic to advanced. Run: python levels.py"""
# Basic: define and call
def square(n):
    return n * n
print(square(4))

# Intermediate: defaults, *args, **kwargs, scope
def report(title, *scores, **details):
    total = sum(scores)          # local variable
    print(title, total, details)
report("Asha", 10, 20, city="Pune")

# Advanced: functions as values, closures, recursion
def make_multiplier(factor):
    def multiply(n):
        return n * factor        # remembers factor
    return multiply

double = make_multiplier(2)
print(double(21))

def depth(data):
    return 1 + max(map(depth, data), default=0) if isinstance(data, list) else 0
print(depth([1, [2, [3]]]))
