# Day 4: Strings, Lists, Tuples, Sets and Dictionaries

## Explanation
These hold many values together.

| Type | Example | Ordered | Changeable | Duplicates | Use for |
|---|---|---|---|---|---|
| str | `"python"` | yes | no | yes | text |
| list | `[1, 2, 3]` | yes | yes | yes | a to-do list |
| tuple | `(10, 20)` | yes | no | yes | fixed data such as coordinates |
| set | `{1, 2, 3}` | no | yes | no | unique values |
| dict | `{"name": "Ravi"}` | insertion order | yes | keys are unique | looking up by name |

**Indexing and slicing** (counting starts at 0):
```python
word = "python"
word[0]    # 'p'
word[-1]   # 'n'
word[0:3]  # 'pyt'
```

## Why this matters later
An API sends data as JSON, which looks almost exactly like Python dictionaries and lists.

## Common mistakes
- Using an index that does not exist (`IndexError`).
- Writing `{}` for an empty set. That makes an empty dict; use `set()`.

## Practice
1. Reverse a string and check whether it is a palindrome.
2. Find the largest and second largest number in a list.
3. Count how often each word appears in a sentence, using a dictionary.

## Basic to advanced
1. **Learn:** run `python levels.py` and read [levels.py](levels.py).
2. **Practice:** complete [practice.py](practice.py), then run `python practice.py`.

| Level | Function | Task |
|---|---|---|
| Basic | `is_palindrome` | ignore case and spaces. |
| Intermediate | `word_count` | return {word: count}, ignoring case. |
| Advanced | `group_anagrams` | return lists of words made of the same letters, in first-seen order. |
