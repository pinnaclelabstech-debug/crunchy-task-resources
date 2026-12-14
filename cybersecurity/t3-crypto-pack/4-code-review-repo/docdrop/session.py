"""Remember-me sessions stored in a cookie."""
import base64
import pickle


def dump_session(data):
    return base64.b64encode(pickle.dumps(data)).decode()


def load_session(cookie_value):
    if not cookie_value:
        return {}
    return pickle.loads(base64.b64decode(cookie_value))
