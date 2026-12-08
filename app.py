from flask import Flask, redirect, render_template, request, url_for
from markupsafe import escape

app = Flask(__name__)


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        name = request.form.get("nm", "").strip()

        if not name:
            return render_template("login.html", error="Nama wajib diisi.")

        return redirect(url_for("success", name=name))

    return render_template("login.html")


@app.route("/success/<name>")
def success(name):
    return f"welcome {escape(name)}"


if __name__ == "__main__":
    app.run(debug=True)