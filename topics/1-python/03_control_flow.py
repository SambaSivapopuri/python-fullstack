"""LEVEL: Beginner. if, match, for, while, break, continue, patterns."""

marks = 72
if marks >= 90:
    print("A")
elif marks >= 60:
    print("B")
else:
    print("C")

print("even" if marks % 2 == 0 else "odd")

for i in range(2, 11, 2):            # start, stop, step
    print(i, end=" ")
print()

count = 0
while True:
    count += 1
    if count == 2:
        continue                     # skip 2
    if count > 4:
        break                        # stop
    print("count", count)

for index, fruit in enumerate(["apple", "kiwi"], start=1):
    print(index, fruit)

for name, score in zip(["Asha", "Ravi"], [90, 80]):
    print(name, score)

# Patterns
for i in range(1, 5):
    print(" " * (4 - i) + "* " * i)

day = "sun"
match day:
    case "sat" | "sun":
        print("Weekend")
    case _:
        print("Weekday")

# TRY IT: print FizzBuzz from 1 to 30.
