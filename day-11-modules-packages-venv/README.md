# Day 11: Modules, Packages, Virtual Environments and pip

## Explanation
- **Module:** one `.py` file.
- **Package:** a folder of modules (with `__init__.py`).
- **pip:** installs packages written by others.
- **Virtual environment:** a private set of packages for one project, so projects do not clash.

## Commands (Windows PowerShell)
```
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install requests
pip freeze > requirements.txt
pip install -r requirements.txt
deactivate
```
On macOS or Linux, activate with `source .venv/bin/activate`.

If PowerShell blocks activation, run once:
`Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`

**Never commit `.venv` to Git.** Share `requirements.txt` instead.

## Example
`shop/` is a package and `main.py` uses it:
```
python main.py
```

## Practice
1. Create a virtual environment and install `requests`.
2. Add a `tax.py` module to the `shop` package.
3. What does `if __name__ == "__main__":` do? (Code under it runs only when that file is run directly.)

## Basic to advanced
1. **Learn:** run `python levels.py` and read [levels.py](levels.py).
2. **Practice:** complete [practice.py](practice.py), then run `python practice.py`.

| Level | Function | Task |
|---|---|---|
| Basic | `hypotenuse` | use the math module. |
| Intermediate | `in_venv` | True when running inside a virtual environment. |
| Advanced | `call` | import a module by name (importlib) and call the named function. |
