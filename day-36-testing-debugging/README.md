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
