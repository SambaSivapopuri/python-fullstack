"""LEVEL: Beginner to Intermediate. Strings."""
import re

s = "  Python Full Stack  "
print(s.strip(), s.lower(), s.upper(), sep="|")
word = s.strip()
print(word[0], word[-1], word[0:6], word[::-1], len(word))
print(word.split(), "-".join(word.split()))
print(word.replace("Stack", "Course"), word.find("Full"), word.count("l"))
print(word.startswith("Py"), "123".isdigit(), "abc".isalpha())

# Strings cannot be changed; build a new one
print("J" + word[1:])

# Multi-line and raw strings
print("""line one
line two""")
print(r"C:\new\folder")

# Advanced: regular expressions
text = "Contact: asha@example.com, ravi@test.org. Phone 98765-43210"
print(re.findall(r"[\w.]+@\w+\.\w+", text))
match = re.search(r"(\d{5})-(\d{5})", text)
print(match.group(), match.group(1))
print(re.sub(r"\d", "*", "PIN 4321"))

# TRY IT: count vowels, then check whether a word is a palindrome.
