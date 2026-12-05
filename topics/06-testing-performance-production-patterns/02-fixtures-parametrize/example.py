"""Fixtures & parametrize ka idea, bina pytest ke: python3 example.py
pytest ye sab automatically karta hai; yahan haath se dikhaya hai taaki 'andar kya hota hai' samajh aaye.
"""

import contextlib
import sqlite3


# 1. Fixture = generator: yield se pehle setup, baad mein teardown
def db_fixture():
    print("   [setup] in-memory DB banaya")
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT)")
    try:
        yield conn
    finally:
        conn.close()
        print("   [teardown] DB close")

def run_with_fixture(fixture, func):
    """pytest jaisa mini runner: fixture banao, function ko do, cleanup karo."""
    with contextlib.contextmanager(fixture)() as resource:
        return func(resource)

def insert_and_count(db):
    db.execute("INSERT INTO users(name) VALUES ('ravi')")
    return db.execute("SELECT COUNT(*) FROM users").fetchone()[0]

print("1. fixture ke saath:")
print("   count =", run_with_fixture(db_fixture, insert_and_count))
print("   dobara (naya DB, isolation):")
print("   count =", run_with_fixture(db_fixture, insert_and_count))


# 2. Factory fixture: customizable objects
def make_user_factory():
    counter = 0
    def make_user(name="test", role="viewer"):
        nonlocal counter
        counter += 1
        return {"id": counter, "name": name, "role": role}
    return make_user

make_user = make_user_factory()
print("2. factory:", make_user(), make_user(name="admin", role="admin"))


# 3. Parametrize = ek logic, kai inputs
def is_strong_password(pw: str) -> bool:
    return len(pw) >= 8 and any(c.isdigit() for c in pw) and any(c.isupper() for c in pw)

params = [
    ("short", "Ab1", False),
    ("no digit", "Abcdefgh", False),
    ("no upper", "abcdefg1", False),
    ("valid", "Abcdefg1", True),
]
print("3. parametrize jaisa:")
for case_id, pw, expected in params:
    got = is_strong_password(pw)
    print(f"   [{case_id:<9}] {pw!r:<12} expected={expected!s:<5} got={got!s:<5} {'PASS' if got == expected else 'FAIL'}")
