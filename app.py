from datetime import datetime
from flask import Flask, abort, redirect, render_template, request, url_for

app = Flask(__name__)

posts = [
    {"id": 1, "name": "太郎", "body": "はじめまして", "created_at": "2026-12-09 13:00"},
    {"id": 2, "name": "花子", "body": "はい、はじめまして", "created_at": "2026-12-09 13:05"},
]

@app.route("/")
def index():
    return render_template("index.html", posts=posts, errors=[], name="", body="")

@app.post("/")
def create_post():
    name = request.form.get("name", "").strip()
    body = request.form.get("body", "").strip()

    errors = []
    if not name:
        errors.append("表示名を入力してください。")
    elif len(name) > 30:
        errors.append("表示名は30文字以内で入力してください。")

    if not body:
        errors.append("本文を入力してください。")
    elif len(body) > 500:
        errors.append("本文は500文字以内で入力してください。")

    if errors:
        return render_template("index.html", posts=posts, errors=errors, name=name, body=body), 400

    new_id = len(posts) + 1
    created_at = datetime.now().strftime("%Y-%m-%d %H:%M")

    new_post = {
        "id": new_id,
        "name": name,
        "body": body,
        "created_at": created_at,
    }
    posts.append(new_post)
    return redirect(url_for("index"), code=303)

@app.route("/posts/<int:post_id>")
def detail(post_id):
    for post in posts:
        if post["id"] == post_id:
            return render_template("detail.html", post=post)
    abort(404)

if __name__ == "__main__":
    app.run(port=8000, debug=True)