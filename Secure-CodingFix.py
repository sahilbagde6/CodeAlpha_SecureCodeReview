"""Safer local example using parameterized SQL and salted password hashes."""

import hashlib
import hmac
import os
import sqlite3

ITERATIONS = 310_000


def hash_password(password: str, salt: bytes | None = None) -> str:
    salt = salt or os.urandom(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, ITERATIONS)
    return f"{salt.hex()}:{digest.hex()}"


def verify_password(password: str, encoded_hash: str) -> bool:
    try:
        salt_hex, digest_hex = encoded_hash.split(":", 1)
        salt = bytes.fromhex(salt_hex)
        expected = bytes.fromhex(digest_hex)
    except (ValueError, TypeError):
        return False
    actual = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, ITERATIONS)
    return hmac.compare_digest(actual, expected)


def login(connection: sqlite3.Connection, username: str, password: str):
    """Return the username after a parameterized lookup and hash verification."""
    row = connection.execute(
        "SELECT username, password_hash FROM users WHERE username = ?",
        (username,),
    ).fetchone()
    if row is None or not verify_password(password, row[1]):
        return None
    return row[0]


def main() -> None:
    # Use an in-memory fixture only. Never point this example at real data.
    with sqlite3.connect(":memory:") as connection:
        connection.execute("CREATE TABLE users (username TEXT PRIMARY KEY, password_hash TEXT)")
        connection.execute(
            "INSERT INTO users VALUES (?, ?)",
            ("demo", hash_password("training-only")),
        )
        print("Correct demo login accepted:", login(connection, "demo", "training-only") == "demo")
        print("Injection-shaped login rejected:", login(connection, "' OR '1'='1' -- ", "incorrect") is None)


if __name__ == "__main__":
    main()
