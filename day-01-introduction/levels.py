"""Day 1: basic to advanced. Run: python levels.py"""
# Basic: print text
print("Hello")

# Intermediate: store values and format them
name = "Asha"
print(f"Welcome, {name}!")

# Advanced: ask Python about your environment
import platform
import sys
print("Python", platform.python_version(), "on", platform.system())
print("Interpreter:", sys.executable)
