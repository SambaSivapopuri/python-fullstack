"""LEVEL: Beginner. Operators, input, output formatting."""

print(7 + 2, 7 - 2, 7 * 2, 7 / 2, 7 // 2, 7 % 2, 7 ** 2)
print(5 > 3 and 2 > 8, 5 > 3 or 2 > 8, not True)
print("a" in "cat", 3 not in [1, 2])
print(10 < 15 < 20)                  # chained comparison

total = 100
total += 50
total //= 4
print(total)

# input() always returns text
entered = input("Enter a number (or press Enter): ") or "8"
number = int(entered)
print(f"Double is {number * 2}")

# Formatting
price = 1234.5
print(f"{price:.2f} | {price:,.1f} | {price:>12} | {0.256:.1%}")
print("a", "b", "c", sep="-", end="!\n")

# TRY IT: read three marks and print total and percentage with 2 decimals.
