import importlib.util
from pathlib import Path
import sqlite3
import unittest


ROOT = Path(__file__).resolve().parents[1]


def load_module(filename: str, module_name: str):
    spec = importlib.util.spec_from_file_location(module_name, ROOT / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


vulnerable = load_module("Secure-Coding.py", "vulnerable_example")
secure = load_module("Secure-CodingFix.py", "secure_example")


class LoginExampleTests(unittest.TestCase):
    def test_vulnerable_example_demonstrates_injection(self):
        with sqlite3.connect(":memory:") as connection:
            connection.execute("CREATE TABLE users (username TEXT, password TEXT)")
            connection.execute("INSERT INTO users VALUES (?, ?)", ("demo", "correct"))
            self.assertIsNotNone(vulnerable.login(connection, "' OR '1'='1' -- ", "wrong"))

    def test_parameterized_example_rejects_injection_and_accepts_valid_password(self):
        with sqlite3.connect(":memory:") as connection:
            connection.execute("CREATE TABLE users (username TEXT PRIMARY KEY, password_hash TEXT)")
            connection.execute(
                "INSERT INTO users VALUES (?, ?)",
                ("demo", secure.hash_password("correct")),
            )
            self.assertIsNone(secure.login(connection, "' OR '1'='1' -- ", "wrong"))
            self.assertEqual(secure.login(connection, "demo", "correct"), "demo")


if __name__ == "__main__":
    unittest.main()
