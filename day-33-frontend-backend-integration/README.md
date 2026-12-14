# Day 33: Connecting React to a Flask API

## Explanation
```
React --fetch('/api/tasks')--> Flask --> data
React <----------JSON--------- Flask
```
Browsers block calls between different origins unless the server allows it (**CORS**).
React runs on port 5173 and Flask on 5000. While developing, Vite's **proxy** forwards `/api` to Flask.

Always handle three states: **loading**, **error** and **data**.
`fetch` does not fail on a 404 or 500, so check `response.ok`.

## Run
Terminal 1:
```
cd backend
pip install flask
python app.py
```
Terminal 2: create a Vite project (Day 30), copy in `frontend/vite.config.js` and `frontend/src/App.jsx`, then `npm run dev`.

## Practice
1. Add a delete button (add a `DELETE` route too).
2. Stop Flask and see how the error appears.
