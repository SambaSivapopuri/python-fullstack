# Day 38: Deploying the Backend, Frontend and Database

## The plan
| Part | Where it can go (examples) |
|---|---|
| Flask API | Render, Railway, PythonAnywhere |
| React build | Netlify, Vercel, Render static site |
| Database | managed PostgreSQL from the host |

Free plans and limits change often, so check the current terms.

## Backend
```
pip install -r requirements.txt
gunicorn app:app                                  # Linux hosts
waitress-serve --listen=0.0.0.0:8000 app:app      # works on Windows too
```
Set `SECRET_KEY` and `DATABASE_URL` in the host's dashboard.
PostgreSQL also needs a driver such as `psycopg`, and a URL starting `postgresql+psycopg://`.
SQLite files can be **erased** on redeploy on many hosts.

## Frontend
```
npm run build
```
Upload the `dist/` folder. The Vite proxy works **only in development**. In production, either
- add a rewrite rule on the host that sends `/api/*` to the backend, or
- use the full backend URL and allow your frontend's origin with `flask-cors`.

React Router sites also need a rewrite of all other paths to `/index.html`.

## After deploying
1. Open the site and test every feature.
2. Read the server logs.

## Practice
Deploy the Day 33 application and share the link.

## Try a production server now
```
pip install -r requirements.txt
python app.py
```
Open http://localhost:8000/health. Stop with Ctrl+C.

## Basic to advanced
1. **Learn:** run `python levels.py` and read [levels.py](levels.py).
2. **Practice:** complete [practice.py](practice.py), then run `python practice.py`.

| Level | Function | Task |
|---|---|---|
| Basic | `add_health` | GET /health returns {"status": "ok"}. |
| Intermediate | `add_security` | every response has header X-Frame-Options: DENY. |
| Advanced | `add_not_found` | unknown URLs return JSON {"error": "not found"} with status 404. |
