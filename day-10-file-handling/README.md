# Day 10: Text, CSV, JSON and Directories

## Explanation
Variables are lost when a program ends. Files keep data.

| Mode | Meaning |
|---|---|
| `r` | read |
| `w` | write (erases old content) |
| `a` | append (adds at the end) |

Always use `with open(...)`. It closes the file for you.

| Format | Looks like | Python module |
|---|---|---|
| Text | plain lines | none needed |
| CSV | rows and columns, opens in Excel | `csv` |
| JSON | like dicts and lists, used by APIs | `json` |

`pathlib.Path` works with folders and paths on every operating system.

## Practice
1. Save five names to a file and count the lines.
2. Store student marks in CSV and find the topper.
3. Build a small contact book saved as JSON.

## Basic to advanced
1. **Learn:** run `python levels.py` and read [levels.py](levels.py).
2. **Practice:** complete [practice.py](practice.py), then run `python practice.py`.

| Level | Function | Task |
|---|---|---|
| Basic | `count_lines` | number of lines in a text file. |
| Intermediate | `save_and_load` | write data as JSON to path, read it back and return it. |
| Advanced | `topper` | CSV has columns name,marks. Return the name with the highest marks. |
