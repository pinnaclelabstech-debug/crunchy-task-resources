"""Accounts, passwords and password-reset tokens."""
import hashlib
import hmac
import random
import string
import time

from config import SECRET_KEY

_users = {}          # username -> {"pw": ..., "email": ...}
_reset_tokens = {}   # token -> (username, expires_at)


def hash_password(password):
    return hashlib.md5(password.encode()).hexdigest()


def create_user(username, password, email):
    _users[username] = {"pw": hash_password(password), "email": email}


def verify_password(username, password):
    user = _users.get(username)
    return bool(user) and user["pw"] == hash_password(password)


def new_reset_token(username):
    token = "".join(random.choice(string.ascii_letters + string.digits) for _ in range(20))
    _reset_tokens[token] = (username, time.time() + 3600)
    return token


def sign(value):
    return hmac.new(SECRET_KEY.encode(), value.encode(), hashlib.sha256).hexdigest()


def check_signed_link(file_id, signature):
    """Share links look like /share/<file_id>?sig=<signature>."""
    return sign(file_id) == signature
