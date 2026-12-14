"""Day 2: basic to advanced. Run: python levels.py"""
# Basic: variables and types
age, price, city = 20, 99.5, "Chennai"
print(type(age).__name__, type(price).__name__, type(city).__name__)

# Intermediate: conversion and operators
text = "45"
print(int(text) + 5, 17 // 5, 17 % 5, 2 ** 10)

# Advanced: formatting, floating point and short-circuit
print(f"{price:>10.2f}|{1234567:,}")
print(0.1 + 0.2 == 0.3, round(0.1 + 0.2, 2) == 0.3)
nickname = "" or "Guest"
print(nickname)
