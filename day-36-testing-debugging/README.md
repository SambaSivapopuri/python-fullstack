# Day 36: Testing, Debugging and Error Handling

## Explanation
| Test type | Checks |
|---|---|
| Unit test | one function |
| API / integration test | routes working together |
| End-to-end test | the whole app, like a user |

Write each test as **Arrange, Act, Assert**. Test success **and** failure cases.

## Run
```
pip install flask pytest
pytest -v
```

## Debugging
1. Reproduce the problem.
2. Read the error message.
3. Find where the data first goes wrong (breakpoints or `logging`).
4. Fix it, then add a test so it does not return.

## Practice
1. Break `discount()` and see which test fails.
2. Add a test for a price of zero.

## Basic to advanced
1. **Learn:** run `python levels.py` and read [levels.py](levels.py).
2. **Practice:** complete [practice.py](practice.py), then run `python practice.py`.

| Level | Function | Task |
|---|---|---|
| Basic | `average` | fix for empty lists: return 0. |
| Intermediate | `last_n` | last n items. Careful: n = 0 must give [] (test the edge case). |
| Advanced | `notify_all` | call mailer.send(user) for every user; return how many succeeded (errors are skipped). |
