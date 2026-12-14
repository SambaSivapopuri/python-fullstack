"""Day 36: basic to advanced. Run: python levels.py"""
import logging
from unittest.mock import Mock

# Basic: assert
def add(a, b):
    return a + b
assert add(2, 3) == 5

# Intermediate: logging is better than print for debugging
logging.basicConfig(level=logging.DEBUG, format="%(levelname)s %(message)s")
logging.debug("add(2, 3) = %s", add(2, 3))

# Advanced: a mock stands in for a slow or external service
def welcome(user, mailer):
    mailer.send(user, "Welcome")
mailer = Mock()
welcome("asha", mailer)
mailer.send.assert_called_once_with("asha", "Welcome")
print("Tests passed")
