# Day 34: Authentication and Application Security

## Login flow
1. **Register:** store a **hash** of the password, never the password.
2. **Login:** compare the password with the hash and give back a signed **token**.
3. **Each request:** send `Authorization: Bearer <token>`.
4. **Authorization:** check what this user is allowed to do.

## Secure coding checklist
- [ ] Hash passwords
- [ ] Use parameterized queries or an ORM
- [ ] Validate all input
- [ ] Keep secrets in environment variables, never in Git
- [ ] Use HTTPS in production
- [ ] Turn debug mode off in production
- [ ] Give the same message for wrong username and wrong password
- [ ] Limit repeated login attempts

## Run
```
pip install flask
python app.py
```

## Practice
1. Add an admin-only route.
2. Why should the token expire?
