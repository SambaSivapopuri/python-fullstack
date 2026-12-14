# Day 39: Capstone: Student Task Manager

A complete full stack application: **React** + **Flask** + **SQLite**.

## Features
- Register and login (hashed passwords, tokens)
- Add, complete and delete tasks
- Each user sees only their own tasks

## API
| Method | URL | Purpose |
|---|---|---|
| POST | `/api/register` | create an account |
| POST | `/api/login` | get a token |
| GET, POST | `/api/tasks` | list, add |
| PATCH, DELETE | `/api/tasks/<id>` | complete, remove |

## Run the backend
```
cd backend
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest
python app.py
```
## Run the frontend
```
npm create vite@latest web -- --template react
```
Copy `frontend/vite.config.js` and `frontend/src/App.jsx` into `web`, then:
```
cd web
npm install
npm run dev
```

## Build on it
- Due dates and priority
- Search and filter
- Edit a task title

Note: the token is kept in React state, so refreshing the page logs you out. Discuss the trade-offs of other storage choices.
