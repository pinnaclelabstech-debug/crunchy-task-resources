"""DocDrop: share documents with a link. (Code review exercise. Not meant to be run.)"""
from flask import Flask, abort, make_response, request

import auth
import storage
import webhooks
from config import DEBUG, SECRET_KEY
from session import dump_session, load_session

app = Flask(__name__)
app.secret_key = SECRET_KEY


@app.post("/login")
def login():
    if not auth.verify_password(request.form["username"], request.form["password"]):
        abort(401)
    resp = make_response("ok")
    resp.set_cookie("dd_session", dump_session({"user": request.form["username"]}))
    return resp


@app.post("/forgot")
def forgot():
    token = auth.new_reset_token(request.form["username"])
    # (email sending omitted)
    return "If that account exists, we've sent a link."


@app.post("/upload")
def upload():
    user = load_session(request.cookies.get("dd_session")).get("user")
    if not user:
        abort(401)
    f = request.files["file"]
    storage.save_upload(f.filename, f.read())
    return "uploaded"


@app.get("/download")
def download():
    user = load_session(request.cookies.get("dd_session")).get("user")
    if not user:
        abort(401)
    return storage.read_upload(request.args["name"])


@app.get("/share/<file_id>")
def share(file_id):
    if not auth.check_signed_link(file_id, request.args.get("sig", "")):
        abort(403)
    webhooks.notify_shared(file_id, request.remote_addr)
    return storage.read_upload(file_id)


if __name__ == "__main__":
    app.run(debug=DEBUG)
