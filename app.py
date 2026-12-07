from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "").strip()

        if not username or not password:
            return render_template(
                "login.html",
                error="Username dan password wajib diisi ya!"
            )

        login_time = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        return redirect(
            url_for("user_profile", username=username, time=login_time)
        )

    return render_template("login.html", error=None)


@app.route("/user/<username>")
def user_profile(username):
    login_time = request.args.get("time", "-")
    return render_template(
        "profile.html",
        username=username,
        login_time=login_time
    )


if __name__ == "__main__":
    app.run(debug=True)