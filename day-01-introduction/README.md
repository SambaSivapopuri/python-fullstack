# Day 1: Introduction to Python Full Stack Development

## What you will learn
- What "full stack" means
- How the parts of a web application fit together
- How to set up your computer

## Explanation
Think of a restaurant.

| Restaurant | Web application | What we use |
|---|---|---|
| Dining area and menu | **Frontend**: what the user sees | HTML, CSS, JavaScript, React |
| Kitchen | **Backend**: rules and processing | Python, Flask |
| Store room | **Database**: saved data | SQL, SQLite |
| Waiter | **API**: carries requests and replies | REST, JSON |

A **full stack developer** can work on all of these.

### How one request travels
```
Browser (React) --request--> Flask server --query--> Database
Browser (React) <--JSON----  Flask server <--rows--  Database
```

## Set up your computer
1. Install **Python** from python.org (on Windows, tick "Add Python to PATH").
2. Install **VS Code** and its Python extension.
3. Install **Git** and **Node.js (LTS)**.

Check each one in a terminal:
```
python --version
git --version
node --version
npm --version
```

## Run your first program
```
python hello.py
```

## Practice
1. Change `hello.py` to print your name, college and goal.
2. Name the frontend, backend and database parts of a food delivery app.

## Basic to advanced
1. **Learn:** run `python levels.py` and read [levels.py](levels.py).
2. **Practice:** complete [practice.py](practice.py), then run `python practice.py`.

| Level | Function | Task |
|---|---|---|
| Basic | `greeting` | return the text  Hello, Full Stack |
| Intermediate | `layer` | part is 'React', 'Flask' or 'SQLite'. Return 'frontend', 'backend' or 'database'. |
| Advanced | `python_is_modern` | return True if the running Python is 3.10 or newer (use sys.version_info). |
