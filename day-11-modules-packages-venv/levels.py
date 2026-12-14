"""Day 11: basic to advanced. Run: python levels.py"""
# Basic: import a module
import math
print(math.sqrt(16))

# Intermediate: import styles
from datetime import date, timedelta
import statistics as stats
print(date(2026, 1, 1) + timedelta(days=40), stats.mean([1, 2, 3]))

# Advanced: inspect modules and installed packages
import sys
from importlib import metadata
print(__name__, sys.path[0])
print("pip version:", metadata.version("pip"))
print("Inside a virtual environment:", sys.prefix != sys.base_prefix)
