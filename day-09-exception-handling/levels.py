"""Day 9: basic to advanced. Run: python levels.py"""
# Basic: try / except
try:
    int("abc")
except ValueError:
    print("Not a number")

# Intermediate: raise, else, finally
def divide(a, b):
    if b == 0:
        raise ValueError("b cannot be zero")
    return a / b
try:
    result = divide(10, 2)
except ValueError as error:
    print(error)
else:
    print(result)
finally:
    print("done")

# Advanced: custom exception, chaining and logging
import logging
class ConfigError(Exception):
    pass
try:
    try:
        {}["port"]
    except KeyError as error:
        raise ConfigError("port is missing") from error
except ConfigError as error:
    logging.warning("%s (cause: %r)", error, error.__cause__)
