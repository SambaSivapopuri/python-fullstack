# Day 35: Git and GitHub

## Explanation
**Git** saves snapshots of your project on your computer. **GitHub** keeps a copy online and helps teams work together.

```
working folder --git add--> staging --git commit--> history --git push--> GitHub
```

## First time setup
```
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

## Daily commands
| Command | Purpose |
|---|---|
| `git init` / `git clone <url>` | start or copy a project |
| `git status` | what changed |
| `git add file` | choose changes |
| `git commit -m "message"` | save a snapshot |
| `git log --oneline` | history |
| `git push` / `git pull` | send / receive |

## Branches and teamwork
```
git switch -c feature/login
git add .
git commit -m "Add login page"
git push -u origin feature/login
```
Open a **Pull Request** on GitHub, get a review, then merge.

A **merge conflict** happens when two people change the same lines. Edit the file, remove the markers, add and commit.

## .gitignore
```
.venv/
__pycache__/
node_modules/
.env
*.db
```

## Practice
1. Create a repository and make three commits.
2. Create a conflict on purpose with a partner and resolve it.

## Watch it happen
```
python git_practice.py
```
