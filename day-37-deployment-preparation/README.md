# Day 37: Environment Variables, Configuration, Production Readiness

## Explanation
The same code runs on your laptop and on a server. Only the **settings** change, so keep them outside the code in **environment variables**.

PowerShell:
```
$env:SECRET_KEY = "a-long-random-value"
python config.py
```

Make a strong key:
```
python -c "import secrets; print(secrets.token_hex(32))"
```

`.env.example` lists the variable names. A real `.env` file is **never** committed.
`config.py` reads real environment variables; it does not load a `.env` file by itself.

## Production checklist
- [ ] Debug off
- [ ] Secrets from the environment
- [ ] `requirements.txt` up to date
- [ ] Production server (gunicorn or waitress), not `app.run`
- [ ] Logging and database backups
- [ ] Tests pass

## Practice
1. Run `config.py` without `SECRET_KEY`. Why is it good that it stops?

## Basic to advanced
1. **Learn:** run `python levels.py` and read [levels.py](levels.py).
2. **Practice:** complete [practice.py](practice.py), then run `python practice.py`.

| Level | Function | Task |
|---|---|---|
| Basic | `get_port` | return env PORT as an int, 5000 if missing. |
| Intermediate | `get_flag` | True for 'true', '1' or 'yes' in any case, otherwise False. |
| Advanced | `missing` | sorted names that are absent or empty. |
