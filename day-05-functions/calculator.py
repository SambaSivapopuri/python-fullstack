def add(*numbers):
    return sum(numbers)


def power(base, exponent=2):
    return base ** exponent


def factorial(n):
    if n <= 1:          # base case
        return 1
    return n * factorial(n - 1)
