"""Day 34: basic to advanced. Run: python levels.py"""
import hashlib, secrets
from itsdangerous import BadSignature, URLSafeTimedSerializer
from werkzeug.security import check_password_hash, generate_password_hash

# Basic: never store the password, store a hash
stored = generate_password_hash("secret123")
print(stored[:30], check_password_hash(stored, "secret123"), check_password_hash(stored, "wrong"))

# Intermediate: the same password gets a different hash each time (salt)
print(generate_password_hash("secret123") != stored)

# Advanced: signed tokens detect tampering
signer = URLSafeTimedSerializer(secrets.token_hex(16))
token = signer.dumps({"user": 1, "role": "student"})
try:
    signer.loads(token + "x", max_age=60)
except BadSignature:
    print("Tampered token rejected")
