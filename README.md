# Secure Code Review: SQL Injection

A focused, local educational example comparing unsafe SQL string construction with parameterized queries and password hashing. The vulnerable function is intentionally unsafe and exists only for an in-memory test demonstration.

## Files

- `Secure-Coding.py` — intentionally vulnerable query, isolated to a disposable in-memory database
- `Secure-CodingFix.py` — parameterized lookup and PBKDF2-HMAC-SHA256 password verification
- `tests/test_login.py` — proves the unsafe example can be bypassed and the safe example rejects that input
- `Demo` — short explanatory text example

## Run

```bash
python Secure-Coding.py
python Secure-CodingFix.py
python -m unittest discover -s tests
```

Python 3.10+ is required. The project uses only the standard library.

## Scope and safety

The vulnerable script is a deliberately insecure teaching sample. It creates only an in-memory database and must not be copied into an application or used with real data. The fixed sample demonstrates parameter binding and password hashing, but it is not a complete authentication system; production systems also need rate limits, account lifecycle controls, secure session management, and operational review.
