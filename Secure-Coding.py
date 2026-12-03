"""Intentionally vulnerable SQL injection example for local education only."""

import sqlite3


def login(connection: sqlite3.Connection, username: str, password: str):
    """Unsafe: string interpolation lets input change the SQL query."""
    query = (
        "SELECT username FROM users "
        f"WHERE username='{username}' AND password='{password}'"
    )
    return connection.execute(query).fetchone()


def main() -> None:
    # Use an in-memory fixture only. Never point this example at real data.
    with sqlite3.connect(":memory:") as connection:
        connection.execute("CREATE TABLE users (username TEXT, password TEXT)")
        connection.execute("INSERT INTO users VALUES (?, ?)", ("demo", "training-only"))
        result = login(connection, "' OR '1'='1' -- ", "incorrect")
        print("SQL injection bypass demonstrated in a disposable database:", bool(result))


if __name__ == "__main__":
    main()
