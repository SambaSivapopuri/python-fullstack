# Day 40: Integration, Testing, Deployment, Presentation, Assessment

## Project checklist
- [ ] React talks to Flask with no console errors
- [ ] Data stays after a restart
- [ ] Login works and users cannot see each other's data
- [ ] Wrong input shows a helpful message
- [ ] Tests pass
- [ ] Code is on GitHub with a README and `.gitignore`
- [ ] No passwords or secret keys in Git
- [ ] Application is deployed

## Presentation (8 to 10 minutes)
1. The problem and who it helps
2. Architecture diagram
3. Database design
4. Live demo
5. One difficulty and how you solved it
6. What you would add next

## Assessment (100 marks)
| Area | Marks |
|---|---|
| Backend and API | 25 |
| Frontend | 20 |
| Database design | 15 |
| Authentication and validation | 10 |
| Testing | 10 |
| Git usage and deployment | 10 |
| Presentation | 10 |

## Viva questions
1. What is the difference between a list and a tuple?
2. What are the four OOP principles?
3. What is the difference between `WHERE` and `HAVING`?
4. How do parameterized queries prevent SQL injection?
5. When do you use PUT and when PATCH?
6. What is the difference between props and state?
7. What is CORS?
8. Why are passwords hashed rather than stored?
9. What is the difference between authentication and authorization?
10. Why should debug mode be off in production?

## Check your running application
With the Day 39 backend running:
```
python smoke_test.py http://127.0.0.1:5000
```

## Basic to advanced
1. **Learn:** run `python levels.py` and read [levels.py](levels.py).
2. **Practice:** complete [practice.py](practice.py), then run `python practice.py`.

| Level | Function | Task |
|---|---|---|
| Basic | `two_sum` | return the indexes of two numbers that add up to target, as a tuple. |
| Intermediate | `balanced` | are the brackets ()[]{} balanced? |
| Advanced | `put` | store the value; when full, drop the least recently used key. |
| Advanced | `get` | return the value (or None) and mark the key as recently used. |
