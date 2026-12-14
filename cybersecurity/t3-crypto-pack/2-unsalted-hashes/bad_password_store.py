"""The 'bad implementation' #2: how the old staff portal stored passwords.

leaked_users.csv was produced by this code. The table leaked.
"""
import hashlib


def store_password(username: str, password: str, db: dict) -> None:
    db[username] = hashlib.sha1(password.encode()).hexdigest()


def check_password(username: str, password: str, db: dict) -> bool:
    return db.get(username) == hashlib.sha1(password.encode()).hexdigest()
